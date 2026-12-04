#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TVBox 源聚合器 —— 零依赖（只用标准库），拉取 / 校验 / 合并 / 发布

用法:
    python aggregate.py                                  # 用默认 config/sources.json
    python aggregate.py -c config/sources.json -o output
    python aggregate.py --probe-sites 400 --jobs 12      # 探测站点存活
    python aggregate.py --max-sites 1200                 # 合并后站点上限
    python aggregate.py --proxy http://127.0.0.1:7890     # 走本地代理

产出:
    output/single.json   单仓聚合（合并所有源的 sites/lives/parses，可直接当配置地址用）
    output/multi.json    多仓订阅（各源独立，App 内可切换，最稳）
    output/status.json   每个源的可用性、站点数、耗时、错误
    output/status.md     人看的表格
退出码: 0 正常；2 所有源都失败
"""
from __future__ import annotations

import argparse
import base64
import concurrent.futures as futures
import gzip
import json
import os
import re
import socket
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
TZ = timezone(timedelta(hours=8))
MAX_BYTES = 24 * 1024 * 1024

_SSL_UNVERIFIED = ssl.create_default_context()
_SSL_UNVERIFIED.check_hostname = False
_SSL_UNVERIFIED.verify_mode = ssl.CERT_NONE


def now_str() -> str:
    return datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S")


# ---------------------------------------------------------------- HTTP
def to_ascii_url(url: str) -> str:
    """中文域名 / 中文路径 / 空格 转成可请求形式。
    urllib 只认纯 ASCII 的 request line，host 要 IDNA，path 要 percent-encode。"""
    url = url.strip().replace(" ", "%20")
    parts = urllib.parse.urlsplit(url)
    if not parts.netloc:
        return url
    userinfo, _, hostport = parts.netloc.rpartition("@")
    host, port = hostport, ""
    if hostport.count(":") == 1 and not hostport.endswith("]"):
        host, _, port = hostport.partition(":")
    try:
        host = host.encode("idna").decode("ascii")
    except Exception:
        pass
    netloc = (userinfo + "@" if userinfo else "") + host + (":" + port if port else "")
    path = urllib.parse.quote(parts.path, safe="/%:@&=+$,;~!*'()[]-._")
    query = urllib.parse.quote(parts.query, safe="/%:@&=+$,;~!*'()[]-._?")
    return urllib.parse.urlunsplit((parts.scheme or "http", netloc, path, query, parts.fragment))


def _origin(url: str) -> str:
    p = urllib.parse.urlsplit(url)
    return f"{p.scheme}://{p.netloc}/"


def absolutize(val, base: str):
    """把 ./svip.jar、spider.jar、//host/x 这类相对路径补成绝对地址。
    不补的话，跨源合并后 jar 会指向错误的域名，几百个站点直接全废。"""
    if not isinstance(val, str) or not val.strip():
        return val
    v = val.strip()
    low = v.lower()
    if low.startswith(("http://", "https://")):
        return v
    if v.startswith("//"):
        return urllib.parse.urlsplit(base).scheme + ":" + v
    if low.startswith(("csp_", "assets:", "./js/", "js/")):
        return v  # 内置 spider 名，不动
    try:
        return urllib.parse.urljoin(base, v)
    except Exception:
        return v


def check_jar(spider: str, timeout: float, proxy: str | None) -> bool:
    """主 spider 必须真能下到，否则所有依赖它的站点白搭。"""
    if not spider:
        return False
    jar = spider.split(";md5;")[0].strip()
    if not jar.lower().startswith(("http://", "https://")):
        return False
    for method in ("HEAD", "GET"):
        try:
            handlers = [urllib.request.HTTPSHandler(context=_SSL_UNVERIFIED)]
            if proxy == "":
                handlers.append(urllib.request.ProxyHandler({}))
            elif proxy:
                handlers.append(urllib.request.ProxyHandler({"http": proxy, "https": proxy}))
            opener = urllib.request.build_opener(*handlers)
            req = urllib.request.Request(to_ascii_url(jar), method=method, headers={
                "User-Agent": UA, "Accept": "*/*"})
            with opener.open(req, timeout=timeout) as resp:
                if method == "HEAD":
                    return True
                return len(resp.read(4096)) > 0
        except urllib.error.HTTPError as e:
            if e.code < 500:
                return False
        except Exception:  # noqa: BLE001
            continue
    return False


def http_get(url: str, timeout: float, retries: int, proxy: str | None = None) -> str:
    """返回响应文本。失败抛异常。兼容 gzip / 自签证书 / UA 回退。"""
    target = to_ascii_url(url)
    variants = [{"User-Agent": UA}, {"User-Agent": "okhttp/3.12.13"}]
    last = None
    for attempt in range(retries + 1):
        for vi, base in enumerate(variants):
            headers = dict(base)
            headers.update({"Accept": "*/*", "Accept-Encoding": "gzip, deflate", "Connection": "close"})
            if vi == 1:
                headers["Referer"] = _origin(target)   # 部分源校验来路
            try:
                handlers = [urllib.request.HTTPSHandler(context=_SSL_UNVERIFIED)]
                if proxy:
                    handlers.append(urllib.request.ProxyHandler({"http": proxy, "https": proxy}))
                elif proxy == "":                           # --no-proxy
                    handlers.append(urllib.request.ProxyHandler({}))
                opener = urllib.request.build_opener(*handlers)
                req = urllib.request.Request(target, headers=headers)
                with opener.open(req, timeout=timeout) as resp:
                    raw = resp.read(MAX_BYTES)
                    enc = (resp.headers.get("Content-Encoding") or "").lower()
                if "gzip" in enc:
                    try:
                        raw = gzip.decompress(raw)
                    except Exception:
                        pass
                return raw.decode("utf-8", "ignore")
            except urllib.error.HTTPError as e:
                last = e
                if e.code not in (401, 403, 406, 429):
                    break            # 404/500 换 UA 也没用
            except Exception as e:   # noqa: BLE001 - 统一重试
                last = e
        time.sleep(min(0.6 * (attempt + 1), 2.0))
    raise last  # type: ignore[misc]


def short_err(e: Exception, limit: int = 90) -> str:
    text = f"{type(e).__name__}: {e}"
    text = re.sub(r"\s+", " ", text).strip()
    return text[:limit]


# ---------------------------------------------------------------- 解析
def strip_jsonc(text: str) -> str:
    """去掉 // 与 /* */ 注释、尾逗号——很多源是手写的 JSONC。"""
    out, i, n = [], 0, len(text)
    in_str = esc = False
    while i < n:
        c = text[i]
        if in_str:
            out.append(c)
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                in_str = False
            i += 1
            continue
        if c == '"':
            in_str = True
            out.append(c)
            i += 1
            continue
        if c == "/" and i + 1 < n and text[i + 1] == "/":
            while i < n and text[i] not in "\r\n":
                i += 1
            continue
        if c == "/" and i + 1 < n and text[i + 1] == "*":
            i += 2
            while i + 1 < n and not (text[i] == "*" and text[i + 1] == "/"):
                i += 1
            i += 2
            continue
        out.append(c)
        i += 1
    s = "".join(out)
    s = re.sub(r",(\s*[}\]])", r"\1", s)          # 尾逗号
    s = re.sub(r"}\s*{", "},{", s)                # 少逗号的对象串接
    return s


def _loads(text: str):
    # strict=False：容忍字符串里的裸换行/控制字符（部分源手写配置就是这样）
    for candidate in (text, strip_jsonc(text)):
        try:
            return json.loads(candidate, strict=False)
        except Exception:
            pass
    i, j = text.find("{"), text.rfind("}")
    if i != -1 and j > i:
        span = text[i:j + 1]
        for candidate in (span, strip_jsonc(span)):
            try:
                return json.loads(candidate, strict=False)
            except Exception:
                pass
    return None


def fetch_config(url: str, timeout: float, retries: int, proxy: str | None) -> dict:
    """下载并解析一个配置，兼容 BOM / base64 / 前后杂质。"""
    text = http_get(url, timeout, retries, proxy).lstrip("\ufeff").strip()
    if not text:
        raise ValueError("empty body")
    obj = _loads(text)
    if isinstance(obj, dict):
        return obj
    # 有些源把配置 base64 编码后直接输出
    compact = re.sub(r"\s+", "", text)
    try:
        decoded = base64.b64decode(compact + "=" * (-len(compact) % 4)).decode("utf-8", "ignore")
    except Exception:
        decoded = ""
    if decoded:
        obj = _loads(decoded)
        if isinstance(obj, dict):
            return obj
    head = re.sub(r"\s+", " ", text[:60])
    raise ValueError(f"not a config (head={head!r})")


def is_multi(obj: dict) -> bool:
    urls = obj.get("urls")
    return isinstance(urls, list) and len(urls) > 0


def is_single(obj: dict) -> bool:
    return isinstance(obj.get("sites"), list) and len(obj["sites"]) > 0


# ---------------------------------------------------------------- 站点探测
def probe_host(site: dict, timeout: float) -> tuple[bool, str]:
    """只探 api 域名是否活着。任何 HTTP 响应（含 403/404）都算活，连不上才算死。
    这样不会因为 CMS 路径不同误杀。"""
    api = site.get("api")
    if not isinstance(api, str) or not api.lower().startswith(("http://", "https://")):
        return True, "skip"  # 本地 jar / 直播源 / 需要 ext 的，无法判定，保留
    parts = urllib.parse.urlsplit(to_ascii_url(api))
    root = f"{parts.scheme}://{parts.netloc}/"
    try:
        req = urllib.request.Request(root, headers={"User-Agent": UA, "Connection": "close"})
        opener = urllib.request.build_opener(urllib.request.HTTPSHandler(context=_SSL_UNVERIFIED))
        with opener.open(req, timeout=timeout) as resp:
            resp.read(2048)
        return True, "ok"
    except urllib.error.HTTPError:
        return True, "http-error"      # 403/404 但服务器在
    except Exception as e:  # noqa: BLE001
        return False, short_err(e, 60)


# ---------------------------------------------------------------- 主流程
class Ctx:
    def __init__(self, a):
        self.timeout = a.timeout
        self.retries = a.retries
        self.proxy = a.proxy
        self.max_depth = a.max_depth
        self.max_children = a.max_children
        self.budget = a.max_fetch
        self.fetched = 0
        self.lock = __import__("threading").Lock()

    def take_budget(self) -> bool:
        with self.lock:
            if self.fetched >= self.budget:
                return False
            self.fetched += 1
            return True


def expand(name: str, url: str, depth: int, ctx: Ctx) -> dict:
    """拉一个源；多仓则递归展开子配置。返回节点树。"""
    node = {"name": name, "url": url, "ok": False, "kind": "?", "ms": 0,
            "sites": 0, "lives": 0, "parses": 0, "error": "", "children": [],
            "site_list": [], "live_list": [], "parse_list": [], "spider": ""}
    t0 = time.time()
    try:
        if not ctx.take_budget():
            raise RuntimeError("fetch budget exhausted")
        obj = fetch_config(url, ctx.timeout, ctx.retries, ctx.proxy)
    except Exception as e:  # noqa: BLE001
        node["ms"] = int((time.time() - t0) * 1000)
        node["error"] = short_err(e)
        return node
    node["ms"] = int((time.time() - t0) * 1000)

    if is_multi(obj):
        node["ok"] = True
        node["kind"] = "multi"
        if depth >= ctx.max_depth:
            node["error"] = "depth limit"
            return node
        for item in obj["urls"][: ctx.max_children]:
            if isinstance(item, dict):
                cu = item.get("url") or item.get("api") or ""
                cn = item.get("name") or cu
            else:
                cu, cn = str(item), str(item)
            if not cu.startswith(("http://", "https://")):
                continue
            child = expand(f"{name}/{cn}", cu, depth + 1, ctx)
            node["children"].append(child)
        for c in node["children"]:
            node["sites"] += c["sites"]
            node["lives"] += c["lives"]
            node["parses"] += c["parses"]
            node["site_list"] += c["site_list"]
            node["live_list"] += c["live_list"]
            node["parse_list"] += c["parse_list"]
        return node

    if is_single(obj) or isinstance(obj.get("lives"), list):
        node["ok"] = True
        node["kind"] = "single"
        node["spider"] = absolutize(obj.get("spider"), url) or ""
        node["site_list"] = []
        for s in (obj.get("sites") or []):
            if not isinstance(s, dict):
                continue
            s = dict(s)
            if s.get("jar"):
                s["jar"] = absolutize(s["jar"], url)
            node["site_list"].append(s)
        node["live_list"] = [x for x in (obj.get("lives") or []) if isinstance(x, dict)]
        node["parse_list"] = [x for x in (obj.get("parses") or []) if isinstance(x, dict)]
        node["sites"] = len(node["site_list"])
        node["lives"] = len(node["live_list"])
        node["parses"] = len(node["parse_list"])
        node["flags"] = obj.get("flags") or []
        node["wallpaper"] = absolutize(obj.get("wallpaper"), url) or ""
        node["ads"] = obj.get("ads") or []
        return node

    node["error"] = "no urls[] and no sites[]"
    return node


def flatten(nodes: list[dict]) -> list[dict]:
    out = []
    for n in nodes:
        if n["kind"] == "single":
            out.append(n)
        for c in n.get("children", []):
            out.extend(flatten([c]))
    return out


def dedupe_key(key: str, used: set[str]) -> str:
    if not key:
        key = "site"
    if key not in used:
        used.add(key)
        return key
    i = 2
    while f"{key}__{i}" in used:
        i += 1
    k = f"{key}__{i}"
    used.add(k)
    return k


def build_single(singles: list[dict], max_sites: int, probe: bool, jobs: int,
                 probe_timeout: float, log, probe_limit: int = 0,
                 ctx: "Ctx | None" = None) -> tuple[dict, dict]:
    # 主 spider：按站点数投票，但必须先验证 jar 真能下载到
    spider_votes: dict[str, int] = {}
    for s in singles:
        if s.get("spider"):
            spider_votes[s["spider"]] = spider_votes.get(s["spider"], 0) + len(s["site_list"])
    primary = ""
    ranked = sorted(spider_votes.items(), key=lambda kv: -kv[1])[:5]
    for cand, votes in ranked:
        if ctx and check_jar(cand, min(probe_timeout, 8), ctx.proxy):
            primary = cand
            log(f"主 spider 验证通过: {cand[:70]} ({votes} 站点依赖)")
            break
    if not primary and ranked:
        primary = ranked[0][0]
        log(f"警告: 所有候选 spider 都下不到，仍用票数最高的 {primary[:70]}")

    sites, seen_pair, used_keys = [], set(), set()
    for src in sorted(singles, key=lambda x: -len(x["site_list"])):
        src_spider = src.get("spider") or ""
        for site in src["site_list"]:
            api = (site.get("api") or "").strip()
            pair = (str(site.get("name") or "").strip(), api)
            if pair in seen_pair and api:
                continue
            seen_pair.add(pair)
            item = dict(site)
            item["key"] = dedupe_key(str(item.get("key") or "").strip(), used_keys)
            if src_spider and primary and src_spider != primary:
                item.setdefault("jar", src_spider)
            item.setdefault("_src", src["name"])
            sites.append(item)

    dead = 0
    if probe and sites:
        head = sites[:probe_limit] if probe_limit > 0 else sites
        tail = sites[len(head):]
        log(f"探测 {len(head)} 个站点域名 ...")
        with futures.ThreadPoolExecutor(max_workers=jobs) as pool:
            results = list(pool.map(lambda s: probe_host(s, probe_timeout), head))
        alive = []
        for site, (ok, _why) in zip(head, results):
            if ok:
                alive.append(site)
            else:
                dead += 1
        sites = alive + tail
        log(f"站点存活 {len(alive)}，掉线 {dead}，未探测 {len(tail)}")

    if max_sites and len(sites) > max_sites:
        log(f"站点超过上限，截断 {len(sites)} -> {max_sites}")
        sites = sites[:max_sites]

    lives, seen_live = [], set()
    for src in singles:
        for item in src["live_list"]:
            k = (str(item.get("name") or ""), str(item.get("url") or item.get("api") or ""))
            if k in seen_live:
                continue
            seen_live.add(k)
            lives.append(item)

    parses, seen_parse = [], set()
    for src in singles:
        for item in src["parse_list"]:
            k = (str(item.get("name") or ""), str(item.get("url") or ""))
            if k in seen_parse:
                continue
            seen_parse.add(k)
            parses.append(item)

    flags = []
    for src in singles:
        for f in (src.get("flags") or []):
            if isinstance(f, str) and f not in flags:
                flags.append(f)

    wallpaper = next((s.get("wallpaper") for s in singles if s.get("wallpaper")), "")
    ads = next((s.get("ads") for s in singles if s.get("ads")), [])

    for s in sites:
        s.pop("_src", None)

    cfg = {"spider": primary, "sites": sites, "lives": lives, "parses": parses, "flags": flags}
    if wallpaper:
        cfg["wallpaper"] = wallpaper
    if ads:
        cfg["ads"] = ads
    stat = {"primary_spider": primary, "sites": len(sites), "lives": len(lives),
            "parses": len(parses), "dead_sites": dead}
    return cfg, stat


def build_multi(nodes: list[dict]) -> dict:
    urls, seen = [], set()

    def norm(u: str) -> str:
        """http/https、末尾斜杠的差异算同一个源"""
        p = urllib.parse.urlsplit(to_ascii_url(u))
        return (p.netloc.lower() + p.path.rstrip("/") + ("?" + p.query if p.query else ""))

    def walk(n):
        if n["ok"] and n["kind"] == "single" and (n["sites"] > 0 or n["lives"] > 0):
            u = to_ascii_url(n["url"])
            k = norm(u)
            if k not in seen:
                seen.add(k)
                urls.append({"name": n["name"], "url": u, "sites": n["sites"]})
        for c in n.get("children", []):
            walk(c)
    for n in nodes:
        walk(n)
    urls.sort(key=lambda x: -x["sites"])
    return {"urls": [{"name": x["name"], "url": x["url"]} for x in urls]}


MIRRORS = [
    ("jsDelivr-gcore",  "https://gcore.jsdelivr.net/gh/{repo}@{br}/{path}"),
    ("jsDelivr-fastly", "https://fastly.jsdelivr.net/gh/{repo}@{br}/{path}"),
    ("jsDelivr-cf",     "https://testingcf.jsdelivr.net/gh/{repo}@{br}/{path}"),
    ("jsDelivr",        "https://cdn.jsdelivr.net/gh/{repo}@{br}/{path}"),
    ("Statically",      "https://cdn.statically.io/gh/{repo}/{br}/{path}"),
    ("gh-proxy",        "https://gh-proxy.com/https://raw.githubusercontent.com/{repo}/{br}/{path}"),
    ("GitHub-raw",      "https://raw.githubusercontent.com/{repo}/{br}/{path}"),
    ("Gitee-镜像",       "https://gitee.com/{user}/tvbox-src/raw/{br}/{path}"),
]


def build_endpoints(repo: str, branch: str = "main") -> list[str]:
    """生成一批等价地址。国内哪条通就用哪条，坏了换下一条，内容完全一样。"""
    user = repo.split("/")[0]
    out = []
    labels = (("精简", "output/single-lite.json"),
              ("单仓", "output/single.json"),
              ("多仓", "output/multi.json"))
    for name, tpl in MIRRORS:
        for label, path in labels:
            out.append(f"{name}|{label}|" + tpl.format(repo=repo, br=branch, path=path, user=user))
    return out


def render_md(nodes: list[dict], stat: dict, state: dict | None = None,
              entries: list[dict] | None = None, endpoints: list[str] | None = None) -> str:
    flat = []
    def walk(n, depth=0):
        flat.append((n, depth))
        for c in n.get("children", []):
            walk(c, depth + 1)
    for n in nodes:
        walk(n)
    disabled = [e for e in (entries or []) if not e.get("enabled", True)]
    lines = [f"# 源状态 · {now_str()}", "",
             f"存活源 {sum(1 for n, _ in flat if n['ok'])}/{len(flat)} · "
             f"合并站点 {stat['sites']} · 直播 {stat['lives']} · 解析 {stat['parses']} · "
             f"掉线站点 {stat['dead_sites']}", ""]
    if endpoints:
        PICK = ("gh-proxy", "jsDelivr", "jsDelivr-gcore", "Statically")  # gh-proxy 无缓存，最准
        heads = {"精简": "**精简版** — 只留实测能出数据的直连站，开 App 最快，电视端推荐这个",
                 "单仓": "**单仓** — 全量 1200+ 站，片源最全",
                 "多仓": "**多仓** — 20 个独立源，App 内可切换"}
        lines += ["## 配置地址（内容完全一致，国内哪条通用哪条）", ""]
        for label in ("精简", "单仓", "多仓"):
            lines += [heads[label], ""]
            for row in endpoints:
                name, lb, url = row.split("|", 2)
                if lb == label and name in PICK:
                    lines.append(f"- `{name}` {url}")
            lines.append("")

    if stat.get("auto_disabled") or disabled:
        lines.append(f"本轮自动停用 {stat.get('auto_disabled', 0)} 个 · "
                     f"复活 {stat.get('reenabled', 0)} 个 · 当前停用 {len(disabled)} 个")
        lines.append("")
    lines += ["| 源 | 状态 | 类型 | 站点 | 直播 | 耗时 | 连败 | 备注 |",
              "|---|---|---|---|---|---|---|---|"]
    for n, d in flat:
        mark = "✅" if n["ok"] else "❌"
        name = ("&nbsp;&nbsp;" * d) + n["name"]
        fails = (state or {}).get(to_ascii_url(n["url"]).rstrip("/"), {}).get("fails", "")
        lines.append(f"| {name} | {mark} | {n['kind']} | {n['sites']} | {n['lives']} | "
                     f"{n['ms']}ms | {fails} | {n['error'][:60]} |")
    if disabled:
        lines += ["", "## 已停用（连续失败达到阈值，每 24 小时复检一次）", ""]
        for e in disabled:
            reason = e.get("disabled_reason") or "手动停用"
            when = e.get("disabled_at") or ""
            lines.append(f"- **{e['name']}** — {reason}" + (f"（{when}）" if when else ""))
            lines.append(f"  `{e['url']}`")
    return "\n".join(lines) + "\n"


def _surl(u: str) -> str:
    return to_ascii_url(u).rstrip("/")


def load_json(path: str, default):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def save_json(path: str, obj) -> None:
    d = os.path.dirname(os.path.abspath(path))
    if d:
        os.makedirs(d, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")


def select_attempts(entries: list[dict], state: dict, retry_hours: float, log) -> list[dict]:
    """启用的一律试；停用的每 retry_hours 小时复检一次。"""
    now = time.time()
    attempts = []
    for e in entries:
        if e.get("enabled", True):
            attempts.append(e)
            continue
        if retry_hours <= 0:
            continue
        st = state.get(_surl(e["url"]), {})
        if now - float(st.get("last_attempt", 0)) >= retry_hours * 3600:
            log(f"复检停用源: {e.get('name', e['url'])}")
            attempts.append(e)
    return attempts


def apply_health(entries: list[dict], attempts: list[dict], nodes: list[dict],
                 state: dict, threshold: int, log) -> dict:
    """成功清零，失败累加；达到阈值自动 enabled=false。
    安全阀：本轮一个源都没成功 → 判定为网络/整站故障，不做任何停用。"""
    now = time.time()
    ok_total = sum(1 for n in nodes if n["ok"])
    by_url = {_surl(e["url"]): n for e, n in zip(attempts, nodes)}
    disabled = reenabled = 0

    for e in entries:
        k = _surl(e["url"])
        st = state.setdefault(k, {"fails": 0, "last_attempt": 0})
        n = by_url.get(k)
        if n is None:
            if not e.get("enabled", True) and not st.get("disabled_at"):
                st["disabled_at"] = now_str()
            continue

        st["last_attempt"] = int(now)
        if n["ok"]:
            if st.get("fails"):
                log(f"恢复: {e.get('name', k)}（此前连续失败 {st['fails']} 次）")
            st["fails"] = 0
            st["last_ok"] = now_str()
            st["last_error"] = ""
            if not e.get("enabled", True):
                e["enabled"] = True
                for f in ("disabled_at", "disabled_reason"):
                    e.pop(f, None)
                reenabled += 1
                log(f"复活并重新启用: {e.get('name', k)}")
        else:
            st["fails"] = int(st.get("fails", 0)) + 1
            st["last_error"] = n["error"][:140]
            if (e.get("enabled", True) and ok_total > 0
                    and st["fails"] >= threshold):
                e["enabled"] = False
                e["disabled_at"] = now_str()
                e["disabled_reason"] = f"连续 {st['fails']} 次失败 · {n['error'][:70]}"
                disabled += 1
                log(f"停用: {e.get('name', k)} —— 连续 {st['fails']} 次失败")

        e["fails"] = st["fails"]
        if e.get("enabled", True):
            e.pop("disabled_reason", None)
            e.pop("disabled_at", None)

    if ok_total == 0:
        log("警告: 本轮 0 个源成功，判定为网络问题，已跳过停用逻辑")
    return {"auto_disabled": disabled, "reenabled": reenabled,
            "ok_total": ok_total, "net_fault": ok_total == 0}


def main() -> int:
    ap = argparse.ArgumentParser(description="TVBox 源聚合器")
    ap.add_argument("-c", "--config", default="config/sources.json")
    ap.add_argument("-o", "--out", default="output")
    ap.add_argument("--timeout", type=float, default=12)
    ap.add_argument("--retries", type=int, default=1)
    ap.add_argument("--proxy", default=os.environ.get("AGG_PROXY") or None)
    ap.add_argument("--no-proxy", action="store_true", help="忽略系统/环境变量里的代理")
    ap.add_argument("--max-depth", type=int, default=2)
    ap.add_argument("--max-children", type=int, default=12)
    ap.add_argument("--max-fetch", type=int, default=80)
    ap.add_argument("--jobs", type=int, default=12)
    ap.add_argument("--probe-sites", nargs="?", const=0, type=int, default=-1,
                    help="探测站点存活；不给值=全部，给数字=最多探测该数量（0=全部）")
    ap.add_argument("--probe-timeout", type=float, default=6)
    ap.add_argument("--max-sites", type=int, default=1500)
    # ---- 死源自动淘汰 ----
    ap.add_argument("--state", default=None, help="健康度状态文件，默认与 config 同级的 state.json")
    ap.add_argument("--fail-threshold", type=int, default=5,
                    help="连续失败多少次自动停用（6 小时一轮 ≈ 30 小时）")
    ap.add_argument("--retry-disabled", type=float, default=24,
                    help="停用后多少小时复检一次，0=永久不再试")
    ap.add_argument("--no-auto-disable", action="store_true", help="只统计不停用")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()

    if a.no_proxy:
        a.proxy = ""
        for k in ("http_proxy", "https_proxy", "HTTP_PROXY", "HTTPS_PROXY", "all_proxy", "ALL_PROXY"):
            os.environ.pop(k, None)

    def log(msg):
        if not a.quiet:
            print(f"[{datetime.now(TZ):%H:%M:%S}] {msg}", flush=True)

    if not os.path.exists(a.config):
        print(f"找不到配置: {a.config}", file=sys.stderr)
        return 2
    conf = load_json(a.config, {})
    entries = [s for s in conf.get("sources", []) if s.get("url")]
    if not entries:
        print("配置里没有源", file=sys.stderr)
        return 2
    if not a.state:
        a.state = os.path.join(os.path.dirname(os.path.abspath(a.config)), "state.json")
    state = load_json(a.state, {})

    attempts = select_attempts(entries, state, a.retry_disabled, log)
    if not attempts:
        print("没有可尝试的源（全部停用且未到复检时间）", file=sys.stderr)
        return 2

    # 地址清单先落盘，后面就算全挂也能拿到（地址本身与源无关）
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    endpoints = build_endpoints(repo) if repo else []
    os.makedirs(a.out, exist_ok=True)
    if endpoints:
        with open(os.path.join(a.out, "endpoints.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(endpoints) + "\n")

    ctx = Ctx(a)
    log(f"开始拉取 {len(attempts)} 个源（启用 {sum(1 for e in entries if e.get('enabled', True))} / "
        f"共 {len(entries)}）")
    with futures.ThreadPoolExecutor(max_workers=min(8, len(attempts))) as pool:
        nodes = list(pool.map(lambda s: expand(s["name"], s["url"], 0, ctx), attempts))
    ok_src = sum(1 for n in nodes if n["ok"])
    log(f"顶层源 {ok_src}/{len(nodes)} 可用")

    # 健康度结算：先落盘，后面就算提前退出也不会丢状态
    health = {"auto_disabled": 0, "reenabled": 0}
    if not a.no_auto_disable:
        health = apply_health(entries, attempts, nodes, state, a.fail_threshold, log)
        conf["sources"] = entries
        save_json(a.state, state)
        save_json(a.config, conf)

    singles = [n for n in flatten(nodes) if n["sites"] > 0 or n["lives"] > 0]
    if not singles:
        os.makedirs(a.out, exist_ok=True)
        with open(os.path.join(a.out, "status.json"), "w", encoding="utf-8") as f:
            json.dump({"updated": now_str(), "error": "all sources failed",
                       "sources": [{"name": n["name"], "url": n["url"], "error": n["error"]}
                                   for n in nodes]}, f, ensure_ascii=False, indent=2)
        print("所有源都失败", file=sys.stderr)
        return 2

    probe = a.probe_sites >= 0
    cfg, stat = build_single(singles, a.max_sites, probe, a.jobs, a.probe_timeout, log,
                             probe_limit=max(a.probe_sites, 0), ctx=ctx)
    multi = build_multi(nodes)

    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "single.json"), "w", encoding="utf-8") as f:
        json.dump(cfg, f, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(a.out, "multi.json"), "w", encoding="utf-8") as f:
        json.dump(multi, f, ensure_ascii=False, indent=2)

    def dump_node(n):
        return {"name": n["name"], "url": n["url"], "ok": n["ok"], "kind": n["kind"],
                "sites": n["sites"], "lives": n["lives"], "parses": n["parses"],
                "ms": n["ms"], "error": n["error"],
                "children": [dump_node(c) for c in n.get("children", [])]}

    status = {"updated": now_str(),
              "summary": {"sources_ok": ok_src, "sources_total": len(nodes),
                          "sources_enabled": sum(1 for e in entries if e.get("enabled", True)),
                          **health, **stat},
              "sources": [dump_node(n) for n in nodes]}
    with open(os.path.join(a.out, "status.json"), "w", encoding="utf-8") as f:
        json.dump(status, f, ensure_ascii=False, indent=2)
    with open(os.path.join(a.out, "status.md"), "w", encoding="utf-8") as f:
        f.write(render_md(nodes, stat, state, entries, endpoints))

    size = os.path.getsize(os.path.join(a.out, "single.json")) / 1024
    log(f"完成: single.json {stat['sites']} 站点 / {stat['lives']} 直播 / "
        f"{size:.0f}KB · multi.json {len(multi['urls'])} 个可用源")
    return 0


if __name__ == "__main__":
    sys.exit(main())
