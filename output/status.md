# 源状态 · 2026-12-06 19:22:01

存活源 41/81 · 合并站点 1727 · 直播 120 · 解析 178 · 掉线站点 60

## 配置地址（内容完全一致，国内哪条通用哪条）

**精简版** — 只留实测能出数据的直连站，开 App 最快，电视端推荐这个

- `jsDelivr-gcore` https://gcore.jsdelivr.net/gh/h836219688-lang/tvbox-src@main/output/single-lite.json
- `jsDelivr` https://cdn.jsdelivr.net/gh/h836219688-lang/tvbox-src@main/output/single-lite.json
- `Statically` https://cdn.statically.io/gh/h836219688-lang/tvbox-src/main/output/single-lite.json
- `gh-proxy` https://gh-proxy.com/https://raw.githubusercontent.com/h836219688-lang/tvbox-src/main/output/single-lite.json

**单仓** — 全量 1200+ 站，片源最全

- `jsDelivr-gcore` https://gcore.jsdelivr.net/gh/h836219688-lang/tvbox-src@main/output/single.json
- `jsDelivr` https://cdn.jsdelivr.net/gh/h836219688-lang/tvbox-src@main/output/single.json
- `Statically` https://cdn.statically.io/gh/h836219688-lang/tvbox-src/main/output/single.json
- `gh-proxy` https://gh-proxy.com/https://raw.githubusercontent.com/h836219688-lang/tvbox-src/main/output/single.json

**多仓** — 20 个独立源，App 内可切换

- `jsDelivr-gcore` https://gcore.jsdelivr.net/gh/h836219688-lang/tvbox-src@main/output/multi.json
- `jsDelivr` https://cdn.jsdelivr.net/gh/h836219688-lang/tvbox-src@main/output/multi.json
- `Statically` https://cdn.statically.io/gh/h836219688-lang/tvbox-src/main/output/multi.json
- `gh-proxy` https://gh-proxy.com/https://raw.githubusercontent.com/h836219688-lang/tvbox-src/main/output/multi.json

本轮自动停用 0 个 · 复活 0 个 · 当前停用 8 个

| 源 | 状态 | 类型 | 站点 | 直播 | 耗时 | 连败 | 备注 |
|---|---|---|---|---|---|---|---|
| 肥猫 | ✅ | single | 40 | 1 | 347ms | 0 |  |
| 王二小 | ✅ | single | 98 | 2 | 233ms | 0 |  |
| 老刘备 | ✅ | single | 234 | 3 | 314ms | 0 |  |
| 小马 | ✅ | single | 62 | 10 | 462ms | 0 |  |
| 4K小盒子 | ✅ | single | 53 | 2 | 56ms | 0 |  |
| 小盒子单仓 | ✅ | single | 54 | 1 | 194ms | 0 |  |
| 小盒子多仓 | ✅ | multi | 105 | 3 | 190ms | 0 |  |
| &nbsp;&nbsp;小盒子多仓/🚀小盒子 | ✅ | single | 54 | 1 | 202ms | 0 |  |
| &nbsp;&nbsp;小盒子多仓/🐔肥猫 | ❌ | ? | 0 | 0 | 2462ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;小盒子多仓/🐟 摸 鱼 | ❌ | ? | 0 | 0 | 539ms | 2 | ValueError: not a config (head='<!doctype html> <html data-d |
| &nbsp;&nbsp;小盒子多仓/🍯毒盒 | ❌ | ? | 0 | 0 | 2581ms |  | URLError: <urlopen error [Errno -5] No address associated wi |
| &nbsp;&nbsp;小盒子多仓/🍯PG线路 | ❌ | ? | 0 | 0 | 3771ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;小盒子多仓/🍯影视仓 | ❌ | ? | 0 | 0 | 2890ms |  | HTTPError: HTTP Error 401: |
| &nbsp;&nbsp;小盒子多仓/🦆神仙线路 | ❌ | ? | 0 | 0 | 2843ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;小盒子多仓/🦆俊于 | ✅ | single | 24 | 2 | 633ms | 0 |  |
| &nbsp;&nbsp;小盒子多仓/😹影视资源 | ❌ | ? | 0 | 0 | 67ms |  | ValueError: not a config (head='<!DOCTYPE html> <html><head> |
| &nbsp;&nbsp;小盒子多仓/😹玄珠 | ❌ | ? | 0 | 0 | 2451ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;小盒子多仓/😹吾爱 | ❌ | ? | 0 | 0 | 42731ms |  | URLError: <urlopen error timed out> |
| &nbsp;&nbsp;小盒子多仓/😹动漫城 | ✅ | single | 27 | 0 | 666ms | 0 |  |
| 拾光多仓 | ✅ | multi | 519 | 40 | 432ms | 0 |  |
| &nbsp;&nbsp;拾光多仓/SVIP📚在线 | ✅ | single | 246 | 20 | 87ms |  |  |
| &nbsp;&nbsp;拾光多仓/备用📚在线 | ❌ | ? | 0 | 0 | 1991ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;拾光多仓/VIP📚在线 | ✅ | single | 246 | 20 | 185ms |  |  |
| &nbsp;&nbsp;拾光多仓/小米📚在线 | ❌ | ? | 0 | 0 | 41843ms |  | URLError: <urlopen error [Errno -3] Temporary failure in nam |
| &nbsp;&nbsp;拾光多仓/动漫城📚在线 | ✅ | single | 27 | 0 | 733ms | 0 |  |
| &nbsp;&nbsp;拾光多仓/喵影视📚在线 | ❌ | ? | 0 | 0 | 2224ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;拾光多仓/小脑斧📚在线 | ❌ | ? | 0 | 0 | 3007ms |  | HTTPError: HTTP Error 401: |
| &nbsp;&nbsp;拾光多仓/小虎斑📚在线 | ❌ | ? | 0 | 0 | 1819ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;拾光多仓/潇洒📚在线 | ❌ | ? | 0 | 0 | 23065ms |  | HTTPError: HTTP Error 502: Bad Gateway |
| &nbsp;&nbsp;拾光多仓/肥猫📚在线 | ❌ | ? | 0 | 0 | 657ms |  | ValueError: not a config (head='<html> <head ><style>*{margi |
| &nbsp;&nbsp;拾光多仓/欧歌📚在线 | ❌ | ? | 0 | 0 | 4153ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;拾光多仓/乐哥📚在线 | ❌ | ? | 0 | 0 | 0ms |  | RuntimeError: fetch budget exhausted |
| 挺好分享 | ✅ | multi | 48 | 7 | 1054ms | 0 |  |
| &nbsp;&nbsp;挺好分享/📛挺好分享 | ✅ | single | 48 | 7 | 1114ms | 0 |  |
| &nbsp;&nbsp;挺好分享/🍳挺好丨讴歌线路 | ❌ | ? | 0 | 0 | 4998ms | 6 | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;挺好分享/🐯小虎斑线路 | ❌ | ? | 0 | 0 | 1805ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;挺好分享/🚀One线路 | ❌ | ? | 0 | 0 | 973ms |  | ValueError: not a config (head='<!-- 344314710553 --> <!DOCT |
| &nbsp;&nbsp;挺好分享/🚀南风线路 | ❌ | ? | 0 | 0 | 2367ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;挺好分享/🚀刘伟线路 | ❌ | ? | 0 | 0 | 3847ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;挺好分享/🚀剪影线路 | ❌ | ? | 0 | 0 | 3926ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;挺好分享/🚀讴歌线路 | ❌ | ? | 0 | 0 | 326ms |  | ValueError: not a config (head='<html> <head> <meta charset= |
| &nbsp;&nbsp;挺好分享/🚀小虎斑线 | ❌ | ? | 0 | 0 | 2300ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;挺好分享/🚀小米线路 | ❌ | ? | 0 | 0 | 2131ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;挺好分享/🚀王二小线 | ❌ | ? | 0 | 0 | 760ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;挺好分享/🚀潇洒专线 | ❌ | ? | 0 | 0 | 2383ms |  | HTTPError: HTTP Error 502: Bad Gateway |
| 科技长青 | ✅ | single | 72 | 0 | 429ms | 0 |  |
| 动漫城 | ✅ | single | 27 | 0 | 1478ms | 0 |  |
| 俊于 | ✅ | single | 24 | 2 | 626ms | 0 |  |
| 挺好分享直链 | ✅ | single | 48 | 7 | 842ms | 0 |  |
| cluntop箱 | ✅ | single | 101 | 17 | 116ms | 0 |  |
| cluntop娱乐 | ✅ | single | 87 | 40 | 123ms | 0 |  |
| cluntop-JS | ✅ | single | 37 | 5 | 116ms | 0 |  |
| cluntop-AA | ✅ | single | 30 | 5 | 106ms | 0 |  |
| 五源v18 | ✅ | single | 55 | 2 | 105ms | 0 |  |
| no7ren-0513 | ✅ | single | 55 | 2 | 102ms | 0 |  |
| WKC验活池 | ✅ | single | 54 | 4 | 120ms | 0 |  |
| WKC备线 | ✅ | single | 54 | 4 | 192ms | 0 |  |
| 橘丸-幸福年年 | ✅ | single | 18 | 2 | 371ms | 0 |  |
| 橘丸-软件小哥 | ✅ | single | 126 | 1 | 747ms | 0 |  |
| 橘丸-刺桐娱乐 | ✅ | single | 27 | 0 | 808ms | 0 |  |
| 橘丸-俊佬在线 | ❌ | ? | 0 | 0 | 42320ms | 1 | URLError: <urlopen error timed out> |
| 橘丸-短剧频道 | ✅ | single | 86 | 7 | 524ms | 0 |  |
| 橘丸-宝盒线路2026 | ✅ | single | 43 | 1 | 342ms | 0 |  |
| 橘丸-夏夏影视 | ✅ | single | 98 | 2 | 403ms | 0 |  |
| 橘丸-王二小备用 | ✅ | single | 28 | 1 | 164ms | 0 |  |
| 橘丸-机缘巧盒凯弟1 | ✅ | single | 98 | 2 | 317ms | 0 |  |
| 橘丸-挺好分享 | ✅ | single | 98 | 2 | 350ms | 0 |  |
| 橘丸-bbm.json | ✅ | single | 123 | 1 | 1008ms | 0 |  |
| 橘丸-DC.txt | ✅ | multi | 106 | 6 | 113ms | 0 |  |
| &nbsp;&nbsp;橘丸-DC.txt/🚀小盒子 | ❌ | ? | 0 | 0 | 88ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬 | ❌ | ? | 0 | 0 | 848ms |  | ValueError: not a config (head='<!DOCTYPE html> <html> <head |
| &nbsp;&nbsp;橘丸-DC.txt/肥猫 | ❌ | ? | 0 | 0 | 644ms |  | ValueError: not a config (head='<html> <head ><style>*{margi |
| &nbsp;&nbsp;橘丸-DC.txt/寳盒 | ✅ | single | 77 | 1 | 46ms |  |  |
| &nbsp;&nbsp;橘丸-DC.txt/王二小 | ❌ | ? | 0 | 0 | 8449ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;橘丸-DC.txt/盒子迷 | ✅ | single | 29 | 5 | 407ms |  |  |
| &nbsp;&nbsp;橘丸-DC.txt/菜妮丝线路 | ❌ | ? | 0 | 0 | 78ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| &nbsp;&nbsp;橘丸-DC.txt/巧技 | ❌ | ? | 0 | 0 | 2465ms | 6 | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬2 | ❌ | ? | 0 | 0 | 808ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬3 | ❌ | ? | 0 | 0 | 621ms |  | ValueError: not a config (head='\x00\x10JFIF\x00\x01\x01\x00 |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬4 | ❌ | ? | 0 | 0 | 2445ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬5 | ❌ | ? | 0 | 0 | 823ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |

## 已停用（连续失败达到阈值，每 24 小时复检一次）

- **讴歌** — 连续 5 次失败 · HTTPError: HTTP Error 403: Forbidden（2026-12-04 21:01:30）
  `http://tv.nxog.top/m/`
- **巧技** — 连续 5 次失败 · URLError: <urlopen error [Errno 11001] getaddrinfo failed>（2026-12-04 21:01:30）
  `http://cdn.qiaoji8.com/tvbox.json`
- **毒盒** — 连续 5 次失败 · URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occur（2026-12-04 21:01:30）
  `https://tv.youdu.fan:666`
- **饭太硬** — 连续 5 次失败 · URLError: <urlopen error [Errno 11001] getaddrinfo failed>（2026-12-04 21:01:30）
  `http://www.xn--sss604efuw.xyz/tv`
- **饭太硬备用** — 连续 5 次失败 · ValueError: not a config (head='<!doctype html><html lang="en"><head><（2026-12-04 21:01:30）
  `http://饭太硬.top/tv`
- **春盈天下** — 连续 5 次失败 · no urls[] and no sites[]（2026-12-04 21:01:30）
  `https://wds.ecsxs.com/230864.json`
- **摸鱼** — 手动停用
  `http://我不是.摸鱼儿.top`
- **pandown** — 手动停用
  `http://pandown.pro/tvbox/tvbox.json`
