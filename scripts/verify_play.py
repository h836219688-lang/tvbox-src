#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
播放自检 + 加 Referer 头 + 按可播排序

    python scripts/verify_play.py output/single-lite.json output/single-clean.json

做三件事：
  1) 真去取一次详情，拿到第一条播放地址，带 Referer 请求它
     —— 200/206 记为「可播」，其余记为不可播
  2) 给每个站写 header（Referer + 移动端 UA）
     TVBox 播放 m3u8 时不带 Referer 会被 CDN 403，这是「点开没反应」的主因
  3) 可播的排前面（搜索时优先命中能播的站），并额外输出 <文件名>-play.json
"""
from __future__ import annotations

import argparse
import concurrent.futures as futures
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aggregate as A  # noqa: E402

UA_MOBILE = "Mozilla/5.0 (Linux; Android 9; SM-G960F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Mobile Safari/537.36"


def _get(url: str, timeout: float) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "okhttp/3.12.13", "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(600_000).decode("utf-8", "ignore").lstrip("\ufeff")


def _playable(url: str, referer: str, timeout: float) -> bool:
    try:
        req = urllib.request.Request(url, headers={
            "Referer": referer, "User-Agent": UA_MOBILE, "Range": "bytes=0-2047"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            r.read(2048)
            return r.status in (200, 206)
    except Exception:  # noqa: BLE001
        return False


def check(site: dict, timeout: float) -> dict:
    out = dict(site)
    api = str(site.get("api", ""))
    if not api.lower().startswith(("http://", "https://")):
        out["_play"] = "skip"
        return out
    base = A.to_ascii_url(api)
    sep = "&" if "?" in base else "?"
    p = urllib.parse.urlsplit(base)
    ref = f"{p.scheme}://{p.netloc}/"
    out["header"] = {"Referer": ref, "User-Agent": UA_MOBILE}
    try:
        lst = (json.loads(_get(f"{base}{sep}ac=list", timeout), strict=False).get("list") or [])
        if not lst:
            out["_play"] = "no-list"
            return out
        vid = lst[0].get("vod_id")
        det = (json.loads(_get(f"{base}{sep}ac=detail&ids={vid}", timeout + 2), strict=False).get("list") or [])
        if not det:
            out["_play"] = "no-detail"
            return out
        urls = [x.split("$")[-1] for x in (det[0].get("vod_play_url") or "").split("#") if x]
        if not urls:
            out["_play"] = "no-play-url"
            return out
        out["_sample"] = str(det[0].get("vod_name") or "")[:24]
        out["_play"] = "ok" if _playable(urls[0], ref, timeout) else "bad-url"
    except Exception as e:  # noqa: BLE001
        out["_play"] = A.short_err(e, 40)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*", default=[])
    ap.add_argument("--timeout", type=float, default=8)
    ap.add_argument("--jobs", type=int, default=16)
    ap.add_argument("--no-sort", action="store_true")
    ap.add_argument("--keep-internal", action="store_true")
    a = ap.parse_args()

    files = a.files or ["output/single-lite.json", "output/single-clean.json"]
    for f in files:
        if not os.path.exists(f):
            continue
        cfg = A.load_json(f, {})
        sites = cfg.get("sites") or []
        print(f"\n{f}: 自检 {len(sites)} 个站 ...")
        with futures.ThreadPoolExecutor(max_workers=a.jobs) as pool:
            checked = list(pool.map(lambda s: check(s, a.timeout), sites))

        ok = [s for s in checked if s.get("_play") == "ok"]
        print(f"  可播 {len(ok)}/{len(checked)}")

        order = {"ok": 0, "skip": 1}
        if not a.no_sort:
            checked.sort(key=lambda s: (order.get(s.get("_play"), 2), 0))

        for s in checked:
            if not a.keep_internal:
                s.pop("_play", None)
                s.pop("_sample", None)

        cfg["sites"] = checked
        with open(f, "w", encoding="utf-8") as fh:
            json.dump(cfg, fh, ensure_ascii=False, separators=(",", ":"))

        play = {"spider": cfg.get("spider", ""),
                "sites": [dict(s) for s in ok],
                "lives": cfg.get("lives", []), "parses": cfg.get("parses", []),
                "flags": cfg.get("flags", [])}
        for s in play["sites"]:
            s.pop("_play", None)
            s.pop("_sample", None)
        pf = f.rsplit(".", 1)[0] + "-play.json"
        with open(pf, "w", encoding="utf-8") as fh:
            json.dump(play, fh, ensure_ascii=False, separators=(",", ":"))
        print(f"  → 只含可播站的版本: {pf}（{len(play['sites'])} 站）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
