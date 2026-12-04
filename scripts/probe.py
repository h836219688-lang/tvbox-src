#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
候选接口批量探测：把搜到的地址丢进来，只保留当下真能用的

    # 探测（只打印）
    python scripts/probe.py http://a.com/x.json http://b.com/y.json

    # 从文本文件读（每行一个地址，# 开头注释）
    python scripts/probe.py --file candidates.txt

    # 探测并把活的直接追加进 config/sources.json
    python scripts/probe.py --file candidates.txt --append config/sources.json

判定标准：能取到配置 && (sites>0 或 lives>0)。多仓会把子配置一起展开计数。
"""
from __future__ import annotations

import argparse
import concurrent.futures as futures
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aggregate as A  # noqa: E402


def label(url: str) -> str:
    p = A.urllib.parse.urlsplit(A.to_ascii_url(url))
    host = p.netloc.lower().replace("www.", "")
    path = p.path.strip("/").split("/")[-1]
    path = path.rsplit(".", 1)[0]
    return f"{host}" + (f"/{path}" if path and path not in ("tvbox", "index") else "")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="*")
    ap.add_argument("--file")
    ap.add_argument("--append")
    ap.add_argument("--timeout", type=float, default=10)
    ap.add_argument("--jobs", type=int, default=12)
    ap.add_argument("--min-sites", type=int, default=5, help="低于该站点数视为不值得收录")
    ap.add_argument("--no-proxy", action="store_true", help="忽略系统环境里的代理")
    a = ap.parse_args()

    if a.no_proxy:
        for k in ("http_proxy", "https_proxy", "HTTP_PROXY", "HTTPS_PROXY", "all_proxy", "ALL_PROXY"):
            os.environ.pop(k, None)

    urls = list(a.urls)
    if a.file:
        with open(a.file, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    urls.append(line)
    seen, uniq = set(), []
    for u in urls:
        k = A.to_ascii_url(u).rstrip("/")
        if k not in seen:
            seen.add(k)
            uniq.append(u)
    if not uniq:
        print("没有候选地址", file=sys.stderr)
        return 2

    class C:
        timeout, retries = a.timeout, 0
        proxy = "" if a.no_proxy else None
        max_depth, max_children, budget = 1, 12, 60
        fetched = 0
        lock = __import__("threading").Lock()

        def take_budget(self):
            return True

    ctx = C()
    print(f"探测 {len(uniq)} 个候选 ...\n")
    with futures.ThreadPoolExecutor(max_workers=a.jobs) as pool:
        nodes = list(pool.map(lambda u: A.expand(label(u), u, 0, ctx), uniq))

    nodes.sort(key=lambda n: (-n["sites"], n["ms"]))
    alive = []
    print(f"{'状态':<4} {'站点':>5} {'直播':>4} {'耗时':>7}  地址")
    print("-" * 96)
    for n in nodes:
        ok = n["ok"] and (n["sites"] > 0 or n["lives"] > 0)
        if ok:
            alive.append(n)
        mark = "✅" if ok else "❌"
        tag = n["kind"] if n["kind"] != "?" else ""
        print(f"{mark:<4} {n['sites']:>5} {n['lives']:>4} {n['ms']:>6}ms  {n['url'][:66]}")
        if not ok and n["error"]:
            print(f"        └ {n['error'][:80]}")

    good = [n for n in alive if n["sites"] >= a.min_sites]
    print(f"\n可用 {len(alive)}/{len(nodes)}，其中站点数 ≥{a.min_sites} 的 {len(good)} 个")

    if a.append:
        path = a.append
        data = {"sources": []}
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
        exist = {A.to_ascii_url(s["url"]).rstrip("/") for s in data.get("sources", [])}
        added = 0
        for n in good:
            u = A.to_ascii_url(n["url"])
            if u.rstrip("/") in exist:
                continue
            data.setdefault("sources", []).append(
                {"name": label(u), "url": u, "enabled": True, "sites": n["sites"]})
            exist.add(u.rstrip("/"))
            added += 1
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(f"已追加 {added} 个到 {path}")
    return 0 if alive else 1


if __name__ == "__main__":
    sys.exit(main())
