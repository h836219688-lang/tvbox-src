#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
采集「橘丸盒子」的接口列表，写入 config/harvest.json

    python scripts/fetch_jsonlist.py                 # 单仓 + 多仓
    python scripts/fetch_jsonlist.py --probe         # 顺便实测，只留能用的
    python scripts/fetch_jsonlist.py --merge         # 直接并进 config/sources.json

列表页把地址放在 <input value="http://..."> 里，旁边有 data-name，
所以不用逆向接口，正则足够。
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aggregate as A  # noqa: E402

PAGES = {
    "单仓": "https://www.juwanhezi.com/jsonlist?type=one",
    "多仓": "https://www.juwanhezi.com/jsonlist?type=many",
}
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
    opener = urllib.request.build_opener(urllib.request.HTTPSHandler(context=A._SSL_UNVERIFIED))
    with opener.open(req, timeout=25) as r:
        return r.read(3_000_000).decode("utf-8", "ignore")


def parse(html: str) -> list[dict]:
    out, seen = [], set()
    # 优先带 data-name 的块：data-name="xxx" ... value="http://..."
    for name, _mid, url in re.findall(r'data-name="([^"]*)"(.{0,1500}?)value="(https?://[^"]+)"', html, re.S):
        u = url.strip()
        if u in seen:
            continue
        seen.add(u)
        out.append({"name": name.strip() or u.split("/")[-1], "url": u})
    # 兜底：任何 input 里的地址
    for url in re.findall(r'value="(https?://[^"]+\.(?:json|txt|php)[^"]*)"', html):
        u = url.strip()
        if u in seen:
            continue
        seen.add(u)
        out.append({"name": u.split("/")[-1] or u, "url": u})
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("-o", "--output", default="config/harvest.json")
    ap.add_argument("--probe", action="store_true", help="实测一遍，只保留能取到配置的")
    ap.add_argument("--min-sites", type=int, default=3)
    ap.add_argument("--merge", action="store_true", help="并进 config/sources.json")
    ap.add_argument("--timeout", type=float, default=10)
    ap.add_argument("--jobs", type=int, default=12)
    a = ap.parse_args()

    rows, seen = [], set()
    for kind, url in PAGES.items():
        try:
            items = parse(fetch(url))
            print(f"{kind}页: 解析到 {len(items)} 条")
        except Exception as e:  # noqa: BLE001
            print(f"{kind}页失败: {A.short_err(e, 60)}")
            continue
        for it in items:
            k = it["url"].rstrip("/")
            if k in seen:
                continue
            seen.add(k)
            rows.append({"name": it["name"], "url": it["url"], "kind": kind, "enabled": True})

    if not rows:
        print("没抓到任何地址", file=sys.stderr)
        return 2

    if a.probe:
        import concurrent.futures as futures

        class C:
            timeout, retries, proxy = a.timeout, 0, None
            max_depth, max_children, budget = 1, 6, 200

            def take_budget(self):
                return True

        print(f"实测 {len(rows)} 条 ...")
        with futures.ThreadPoolExecutor(max_workers=a.jobs) as pool:
            nodes = list(pool.map(lambda r: A.expand(r["name"], r["url"], 0, C()), rows))
        keep = []
        for r, n in zip(rows, nodes):
            ok = n["ok"] and (n["sites"] > 0 or n["lives"] > 0)
            r["sites"] = n["sites"]
            r["alive"] = ok
            if ok and n["sites"] >= a.min_sites:
                keep.append(r)
            print(f"  {'✅' if ok else '✗'} {n['sites']:>4} 站  {r['name'][:14]:<14} {r['url'][:58]}")
        rows = keep
        print(f"可用 {len(rows)} 条")

    A.save_json(a.output, {"sources": rows})
    print(f"写入 {a.output}（{len(rows)} 条）")

    if a.merge:
        cfg_path = "config/sources.json"
        cfg = A.load_json(cfg_path, {"sources": []})
        exist = {A.to_ascii_url(s["url"]).rstrip("/") for s in cfg.get("sources", [])}
        added = 0
        for r in rows:
            u = A.to_ascii_url(r["url"]).rstrip("/")
            if u in exist:
                continue
            exist.add(u)
            cfg["sources"].append({"name": r["name"], "url": r["url"],
                                  "enabled": True, "sites": r.get("sites", 0)})
            added += 1
        A.save_json(cfg_path, cfg)
        print(f"并入 {cfg_path}：新增 {added} 条，共 {len(cfg['sources'])} 条")
    return 0


if __name__ == "__main__":
    sys.exit(main())
