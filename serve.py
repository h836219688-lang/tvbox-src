#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
把聚合结果通过局域网喂给电视（零依赖）

    python serve.py                    # 服务 output/ 目录，端口 8899
    python serve.py -d output -p 8899
    python serve.py --no-cache-check   # 不打印自检

电视端在 影视仓/TVBox 的「配置地址」里填打印出来的 URL 即可。
"""
from __future__ import annotations

import argparse
import http.server
import os
import socket
import socketserver
import sys
import urllib.request


def lan_ips() -> list[str]:
    ips = []
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.settimeout(0.5)
        s.connect(("223.5.5.5", 80))          # 不会真发包，只为拿到出口网卡地址
        ips.append(s.getsockname()[0])
        s.close()
    except Exception:
        pass
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            ip = info[4][0]
            if ip not in ips and not ip.startswith("127."):
                ips.append(ip)
    except Exception:
        pass
    return ips or ["127.0.0.1"]


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # 电视端 App 缓存很凶，强制不缓存，改完立刻生效
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()

    def log_message(self, fmt, *args):
        sys.stdout.write("  %s - %s\n" % (self.address_string(), fmt % args))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("-d", "--dir", default="output")
    ap.add_argument("-p", "--port", type=int, default=8899)
    ap.add_argument("--no-cache-check", action="store_true")
    a = ap.parse_args()

    root = os.path.abspath(a.dir)
    if not os.path.isdir(root):
        print(f"目录不存在: {root}", file=sys.stderr)
        return 2
    if not os.path.exists(os.path.join(root, "single.json")):
        print(f"提示: {root} 里没有 single.json，先跑 aggregate.py", file=sys.stderr)

    handler = lambda *args, **kw: Handler(*args, directory=root, **kw)  # noqa: E731
    socketserver.TCPServer.allow_reuse_address = True
    try:
        httpd = socketserver.ThreadingTCPServer(("0.0.0.0", a.port), handler)
    except OSError as e:
        print(f"端口 {a.port} 起不来: {e}\n换个端口: python serve.py -p 8890", file=sys.stderr)
        return 2

    ips = lan_ips()
    print("=" * 62)
    print(f"  服务目录: {root}")
    print("  电视端「配置地址」填下面任意一条（电视和电脑要同一个 WiFi）:")
    for ip in ips:
        print()
        print(f"    单仓(一锅端)  http://{ip}:{a.port}/single.json")
        print(f"    多仓(可切换)  http://{ip}:{a.port}/multi.json")
    print()
    print("  手机也能打开上面地址预览（先验证电脑这边通不通）")
    print("=" * 62)
    if not a.no_cache_check:
        for ip in ips[:1]:
            try:
                with urllib.request.urlopen(f"http://{ip}:{a.port}/single.json", timeout=3) as r:
                    size = len(r.read())
                print(f"  自检: HTTP {r.status}, {size} 字节 -> 正常\n")
            except Exception as e:  # noqa: BLE001
                print(f"  自检失败: {e}")
                print("  → Windows 防火墙第一次会弹窗，必须勾「专用网络」并允许")
                print("  → 或者改用 http://127.0.0.1:%d 在本机先确认文件能打开\n" % a.port)
    print("  按 Ctrl+C 停止\n")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止")
    finally:
        httpd.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
