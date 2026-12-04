#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成精简版配置：只留「直连、实测能出数据、响应快」的站点

    python scripts/build_lite.py                      # 默认 300 个
    python scripts/build_lite.py --max 200 --max-latency 1500
    python scripts/build_lite.py -i output/single.json -o output/single-lite.json

判定方式：对每个 type 0/1 的直连站真发一次搜索请求（?ac=list），
拿到 JSON 且 list 非空才算可用，同时记录耗时。按耗时排序取前 N 个。
不够数时用 type 3 站按域名响应速度补足（这些站要靠 spider.jar，会慢一点）。
"""
from __future__ import annotations

import argparse
import concurrent.futures as futures
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aggregate as A  # noqa: E402


def probe_cms(site: dict, timeout: float) -> tuple[bool, int, float, str]:
    """真发一次 ac=list。返回 (可用, 条目数, 毫秒, 说明)"""
    api = site.get("api") or ""
    if not api.lower().startswith(("http://", "https://")):
        return False, 0, 0.0, "no-http-api"
    base = A.to_ascii_url(api)
    sep = "&" if "?" in base else "?"
    for ac in ("list", "videolist"):
        url = f"{base}{sep}ac={ac}"
        t0 = time.time()
        try:
            req = urllib.request.Request(url, headers={
                "User-Agent": "okhttp/3.12.13", "Accept": "*/*", "Connection": "close"})
            opener = urllib.request.build_opener(urllib.request.HTTPSHandler(context=A._SSL_UNVERIFIED))
            with opener.open(req, timeout=timeout) as r:
                raw = r.read(400_000)
            ms = (time.time() - t0) * 1000
            body = raw.decode("utf-8", "ignore").lstrip("\ufeff").strip()
            idx = body.find("{")
            obj = json.loads(body[idx:], strict=False) if idx != -1 else None
            if not isinstance(obj, dict):
                return False, 0, ms, "not-json"
            items = obj.get("list") or obj.get("data") or []
            if isinstance(items, dict):
                items = items.get("list") or []
            n = len(items) if isinstance(items, list) else 0
            if n > 0 or obj.get("class"):
                return True, n, ms, "ok"
            return False, 0, ms, "empty"
        except urllib.error.HTTPError as e:
            if e.code in (404, 403):
                return False, 0, (time.time() - t0) * 1000, f"http{e.code}"
        except Exception as e:  # noqa: BLE001
            if ac == "videolist":
                return False, 0, (time.time() - t0) * 1000, A.short_err(e, 40)
    return False, 0, 0.0, "fail"


def dedupe_host(sites: list[dict], per_host: int = 2) -> list[dict]:
    """同一个域名最多留几个，避免某一家资源刷屏"""
    cnt: dict[str, int] = {}
    out = []
    for s in sites:
        try:
            host = urllib.parse.urlsplit(A.to_ascii_url(s.get("api") or "")).netloc.lower()
        except Exception:
            host = ""
        if host and cnt.get(host, 0) >= per_host:
            continue
        cnt[host] = cnt.get(host, 0) + 1
        out.append(s)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("-i", "--input", default="output/single.json")
    ap.add_argument("-o", "--output", default="output/single-lite.json")
    ap.add_argument("--max", type=int, default=300, help="精简版保留多少站点")
    ap.add_argument("--max-latency", type=float, default=2500, help="超过这个毫秒数不要")
    ap.add_argument("--timeout", type=float, default=6)
    ap.add_argument("--jobs", type=int, default=32)
    ap.add_argument("--per-host", type=int, default=2)
    ap.add_argument("--fill-type3", type=int, default=120, help="直连站不够时，补多少个快的 jar 站")
    a = ap.parse_args()

    if not os.path.exists(a.input):
        print(f"找不到 {a.input}，先跑 aggregate.py", file=sys.stderr)
        return 2
    cfg = A.load_json(a.input, {})
    sites = cfg.get("sites") or []
    cms = [s for s in sites if s.get("type") in (0, 1) and isinstance(s.get("api"), str)
           and s["api"].lower().startswith(("http://", "https://"))]
    print(f"输入 {len(sites)} 站，其中直连 CMS 站 {len(cms)} 个，开始实测 ...")

    t0 = time.time()
    with futures.ThreadPoolExecutor(max_workers=a.jobs) as pool:
        results = list(pool.map(lambda s: (s, probe_cms(s, a.timeout)), cms))

    good = []
    for site, (ok, n, ms, why) in results:
        if ok and ms <= a.max_latency:
            s = dict(site)
            s["_ms"] = int(ms)
            s["_n"] = n
            good.append(s)
    good.sort(key=lambda s: s["_ms"])
    print(f"实测通过 {len(good)}/{len(cms)}，耗时 {time.time()-t0:.0f}s")

    picked = dedupe_host(good, a.per_host)[: a.max]

    if len(picked) < a.max and a.fill_type3 > 0:
        need = min(a.max - len(picked), a.fill_type3)
        rest = [s for s in sites if s.get("type") == 3 and s.get("key") not in
                {x.get("key") for x in picked}]
        print(f"直连站不足，从 {len(rest)} 个 jar 站里补 {need} 个（按域名响应速度）")

        def host_ms(s):
            api = s.get("api") or ""
            u = api if api.lower().startswith("http") else ""
            if not u:
                return 99999
            p = urllib.parse.urlsplit(A.to_ascii_url(u))
            try:
                req = urllib.request.Request(f"{p.scheme}://{p.netloc}/",
                                             headers={"User-Agent": A.UA, "Connection": "close"})
                t = time.time()
                opener = urllib.request.build_opener(urllib.request.HTTPSHandler(context=A._SSL_UNVERIFIED))
                with opener.open(req, timeout=a.timeout) as r:
                    r.read(1024)
                return (time.time() - t) * 1000
            except urllib.error.HTTPError:
                return 500.0        # 有响应（403/404）也算活
            except Exception:
                return 99999

        with futures.ThreadPoolExecutor(max_workers=a.jobs) as pool:
            scored = list(pool.map(lambda s: ((host_ms(s)), s), rest))
        scored = [(ms, s) for ms, s in scored if ms < 9000]
        scored.sort(key=lambda x: x[0])
        for ms, s in scored[:need]:
            s = dict(s)
            s["_ms"] = int(ms)
            s["_n"] = -1
            picked.append(s)

    # 精简版里如果全是直连站，就别留 spider：TVBox 会去下载 jar，下不到就报「接口失败」
    if all(x.get("type") in (0, 1) for x in picked):
        spider = ""
    else:
        spider = cfg.get("spider", "")

    for s in picked:
        s.pop("_ms", None)
        s.pop("_n", None)
        s.pop("_src", None)
        # 直连站不需要 jar。带上 jar 字段 TVBox 会去下载那个伪装的 jar，
        # 下不到就整份配置报「接口失败」——这是精简版必须清掉的东西。
        if s.get("type") in (0, 1) and str(s.get("api", "")).lower().startswith(("http://", "https://")):
            s.pop("jar", None)

    out = {"spider": spider, "sites": picked,
           "lives": cfg.get("lives", []), "parses": cfg.get("parses", []),
           "flags": cfg.get("flags", [])}
    if cfg.get("wallpaper"):
        out["wallpaper"] = cfg["wallpaper"]

    with open(a.output, "w", encoding="utf-8") as f:   # 紧凑写：体积小、TV 解析快
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    size = os.path.getsize(a.output) / 1024
    print(f"完成: {a.output}  站点 {len(picked)} / 直播 {len(out['lives'])} / {size:.0f}KB "
          f"（原 {len(sites)} 站 → 精简 {len(picked)} 站）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
