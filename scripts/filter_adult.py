#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
成人内容过滤：整站删 or 分类屏蔽

    python scripts/filter_adult.py                       # 处理 output/single*.json
    python scripts/filter_adult.py output/single.json output/single-lite.json
    python scripts/filter_adult.py --dry-run             # 只报告不写回

规则（config/filter.json）：
  1) 站点名 / api / key 命中 block_names          → 整站删除
  2) type 0/1 直连站，拉真实分类列表：
       成人分类占比 >= 0.28                      → 整站删除（纯成人站）
       0 < 占比 < 0.28                           → 保留站点，用 categories 白名单
                                                  把成人分类从界面剔除
  3) 直播源名字命中 block_live_keywords            → 删除
"""
from __future__ import annotations

import argparse
import collections
import concurrent.futures as futures
import json
import os
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aggregate as A  # noqa: E402

DROP_RATIO = 0.28


def fetch_classes(api: str, timeout: float) -> list[str]:
    api = A.to_ascii_url(api)
    sep = "&" if "?" in api else "?"
    try:
        req = urllib.request.Request(f"{api}{sep}ac=list", headers={
            "User-Agent": "okhttp/3.12.13", "Accept": "*/*", "Connection": "close"})
        opener = urllib.request.build_opener(urllib.request.HTTPSHandler(context=A._SSL_UNVERIFIED))
        with opener.open(req, timeout=timeout) as r:
            raw = r.read(400_000)
        body = raw.decode("utf-8", "ignore").lstrip("\ufeff").strip()
        i = body.find("{")
        obj = json.loads(body[i:], strict=False) if i != -1 else {}
        cls = obj.get("class") or []
        return [x.get("type_name", "") for x in cls if isinstance(x, dict) and x.get("type_name")]
    except Exception:  # noqa: BLE001
        return []


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*", default=[])
    ap.add_argument("-f", "--filter", default="config/filter.json")
    ap.add_argument("--timeout", type=float, default=7)
    ap.add_argument("--jobs", type=int, default=24)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--strict", action="store_true",
                    help="严格模式：站内只要出现成人分类就整站删除（搜索/最新也不会漏）")
    a = ap.parse_args()

    files = a.files or ["output/single.json", "output/single-lite.json"]
    files = [f for f in files if os.path.exists(f)]
    if not files:
        print("没有可处理的文件", file=sys.stderr)
        return 2
    filt = A.load_json(a.filter, {})
    names = [x.lower() for x in filt.get("block_names", [])]
    live_kw = [x for x in filt.get("block_live_keywords", [])]

    cfgs = {f: A.load_json(f, {}) for f in files}

    # 收集所有需要查分类的站（同一个 api 只查一次）
    apis = set()
    for cfg in cfgs.values():
        for s in cfg.get("sites", []):
            api = str(s.get("api", ""))
            if s.get("type") in (0, 1) and api.lower().startswith(("http://", "https://")):
                apis.add(api)
    print(f"查询 {len(apis)} 个直连站的分类列表 ...")
    with futures.ThreadPoolExecutor(max_workers=a.jobs) as pool:
        pairs = list(pool.map(lambda u: (u, fetch_classes(u, a.timeout)), sorted(apis)))
    classes = dict(pairs)
    got = sum(1 for v in classes.values() if v)
    print(f"拿到分类的站 {got}/{len(classes)}")

    total_drop = total_mask = total_live = 0
    report = []

    for f, cfg in cfgs.items():
        kept, dropped, masked = [], [], 0
        for s in cfg.get("sites", []):
            blob = f"{s.get('name','')} {s.get('api','')} {s.get('key','')}".lower()
            hit = next((n for n in names if n and n in blob), "")
            if hit:
                dropped.append((s.get("name"), f"名称命中「{hit}」"))
                continue
            api = str(s.get("api", ""))
            if s.get("type") in (0, 1) and api in classes and classes[api]:
                cl = classes[api]
                bad = [c for c in cl if any(k.lower() in c.lower() for k in
                       ["伦理", "福利", "里番", "无码", "有码", "三级", "情色", "成人", "自拍",
                        "女优", "偷拍", "禁片", "麻豆", "AV", "自慰", "人妻", "熟女", "巨乳",
                        "强奸", "乱伦", "性爱", "探花", "黑料", "素人", "换脸", "主播"])]
                ratio = len(bad) / len(cl)
                if bad and (a.strict or ratio >= DROP_RATIO):
                    why = ("含成人分类" if a.strict else "纯成人站")
                    dropped.append((s.get("name"), f"{why}（{len(bad)}/{len(cl)} 分类）"))
                    continue
                if bad:
                    good = [c for c in cl if c not in bad]
                    if not good:
                        dropped.append((s.get("name"), "全部为成人分类"))
                        continue
                    s = dict(s)
                    s["categories"] = ",".join(good)
                    masked += 1
            kept.append(s)

        lives = []
        for lv in cfg.get("lives", []):
            nm = str(lv.get("name", ""))
            if any(k in nm for k in live_kw):
                total_live += 1
                continue
            lives.append(lv)

        cfg["sites"] = kept
        cfg["lives"] = lives
        total_drop += len(dropped)
        total_mask += masked
        print(f"\n{f}: 删除 {len(dropped)} 站 · 屏蔽分类 {masked} 站 · 保留 {len(kept)} 站 · 直播删 {len(cfg.get('lives',[])) and 0 or 0}")
        for n, why in dropped[:40]:
            print(f"   ✗ {str(n)[:26]:<26} {why}")
        if len(dropped) > 40:
            print(f"   ... 另外 {len(dropped)-40} 个")
        report.append({"file": f, "dropped": len(dropped), "masked": masked, "kept": len(kept)})
        if not a.dry_run:
            with open(f, "w", encoding="utf-8") as fh:
                json.dump(cfg, fh, ensure_ascii=False, separators=(",", ":"))

    print(f"\n合计：删除 {total_drop} 站 · 屏蔽分类 {total_mask} 站 · 删直播 {total_live} 条")
    if not a.dry_run:
        print("已写回" if not a.dry_run else "（dry-run，未写回）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
