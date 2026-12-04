# 源状态 · 2026-12-04 22:11:15

存活源 28/57 · 合并站点 1216 · 直播 112 · 解析 157 · 掉线站点 51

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
| 肥猫 | ✅ | single | 40 | 1 | 317ms | 0 |  |
| 王二小 | ✅ | single | 98 | 2 | 226ms | 0 |  |
| 老刘备 | ✅ | single | 234 | 3 | 215ms | 0 |  |
| 小马 | ✅ | single | 62 | 10 | 1123ms | 0 |  |
| 4K小盒子 | ✅ | single | 53 | 2 | 144ms | 0 |  |
| 小盒子单仓 | ✅ | single | 54 | 1 | 252ms | 0 |  |
| 小盒子多仓 | ✅ | multi | 105 | 3 | 248ms | 0 |  |
| &nbsp;&nbsp;小盒子多仓/🚀小盒子 | ✅ | single | 54 | 1 | 273ms | 0 |  |
| &nbsp;&nbsp;小盒子多仓/🐔肥猫 | ❌ | ? | 0 | 0 | 2610ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;小盒子多仓/🐟 摸 鱼 | ❌ | ? | 0 | 0 | 915ms | 1 | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;小盒子多仓/🍯毒盒 | ❌ | ? | 0 | 0 | 2558ms |  | URLError: <urlopen error [Errno -5] No address associated wi |
| &nbsp;&nbsp;小盒子多仓/🍯PG线路 | ❌ | ? | 0 | 0 | 4635ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;小盒子多仓/🍯影视仓 | ❌ | ? | 0 | 0 | 3119ms |  | HTTPError: HTTP Error 401: |
| &nbsp;&nbsp;小盒子多仓/🦆神仙线路 | ❌ | ? | 0 | 0 | 2766ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;小盒子多仓/🦆俊于 | ✅ | single | 24 | 2 | 1256ms | 0 |  |
| &nbsp;&nbsp;小盒子多仓/😹影视资源 | ❌ | ? | 0 | 0 | 114ms |  | ValueError: not a config (head='<!DOCTYPE html> <html><head> |
| &nbsp;&nbsp;小盒子多仓/😹玄珠 | ❌ | ? | 0 | 0 | 2666ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;小盒子多仓/😹吾爱 | ❌ | ? | 0 | 0 | 42671ms |  | URLError: <urlopen error timed out> |
| &nbsp;&nbsp;小盒子多仓/😹动漫城 | ✅ | single | 27 | 0 | 832ms |  |  |
| 拾光多仓 | ✅ | multi | 519 | 40 | 484ms | 0 |  |
| &nbsp;&nbsp;拾光多仓/SVIP📚在线 | ✅ | single | 246 | 20 | 152ms |  |  |
| &nbsp;&nbsp;拾光多仓/备用📚在线 | ❌ | ? | 0 | 0 | 2026ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;拾光多仓/VIP📚在线 | ✅ | single | 246 | 20 | 214ms |  |  |
| &nbsp;&nbsp;拾光多仓/小米📚在线 | ❌ | ? | 0 | 0 | 41077ms |  | URLError: <urlopen error [Errno -3] Temporary failure in nam |
| &nbsp;&nbsp;拾光多仓/动漫城📚在线 | ✅ | single | 27 | 0 | 721ms |  |  |
| &nbsp;&nbsp;拾光多仓/喵影视📚在线 | ❌ | ? | 0 | 0 | 2250ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;拾光多仓/小脑斧📚在线 | ❌ | ? | 0 | 0 | 2947ms |  | HTTPError: HTTP Error 401: |
| &nbsp;&nbsp;拾光多仓/小虎斑📚在线 | ❌ | ? | 0 | 0 | 1738ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;拾光多仓/潇洒📚在线 | ❌ | ? | 0 | 0 | 22634ms |  | TimeoutError: The read operation timed out |
| &nbsp;&nbsp;拾光多仓/肥猫📚在线 | ❌ | ? | 0 | 0 | 722ms |  | ValueError: not a config (head='<html> <head ><style>*{margi |
| &nbsp;&nbsp;拾光多仓/欧歌📚在线 | ❌ | ? | 0 | 0 | 4352ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;拾光多仓/乐哥📚在线 | ❌ | ? | 0 | 0 | 1958ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| 挺好分享 | ✅ | multi | 48 | 7 | 1210ms | 0 |  |
| &nbsp;&nbsp;挺好分享/📛挺好分享 | ✅ | single | 48 | 7 | 1085ms | 0 |  |
| &nbsp;&nbsp;挺好分享/🍳挺好丨讴歌线路 | ❌ | ? | 0 | 0 | 5333ms | 5 | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;挺好分享/🐯小虎斑线路 | ❌ | ? | 0 | 0 | 5356ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;挺好分享/🚀One线路 | ❌ | ? | 0 | 0 | 1222ms |  | ValueError: not a config (head='<!-- 189170568538 --> <!DOCT |
| &nbsp;&nbsp;挺好分享/🚀南风线路 | ❌ | ? | 0 | 0 | 2551ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;挺好分享/🚀刘伟线路 | ❌ | ? | 0 | 0 | 4860ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;挺好分享/🚀剪影线路 | ❌ | ? | 0 | 0 | 4519ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;挺好分享/🚀讴歌线路 | ❌ | ? | 0 | 0 | 503ms |  | ValueError: not a config (head='<html> <head> <meta charset= |
| &nbsp;&nbsp;挺好分享/🚀小虎斑线 | ❌ | ? | 0 | 0 | 2548ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;挺好分享/🚀小米线路 | ❌ | ? | 0 | 0 | 2149ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;挺好分享/🚀王二小线 | ❌ | ? | 0 | 0 | 661ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;挺好分享/🚀潇洒专线 | ❌ | ? | 0 | 0 | 12654ms |  | HTTPError: HTTP Error 502: Bad Gateway |
| 科技长青 | ✅ | single | 72 | 0 | 328ms | 0 |  |
| 动漫城 | ✅ | single | 27 | 0 | 1290ms | 0 |  |
| 俊于 | ✅ | single | 24 | 2 | 650ms | 0 |  |
| 挺好分享直链 | ✅ | single | 48 | 7 | 1387ms | 0 |  |
| cluntop箱 | ✅ | single | 101 | 17 | 101ms | 0 |  |
| cluntop娱乐 | ✅ | single | 87 | 40 | 74ms | 0 |  |
| cluntop-JS | ✅ | single | 37 | 5 | 122ms | 0 |  |
| cluntop-AA | ✅ | single | 30 | 5 | 96ms | 0 |  |
| 五源v18 | ✅ | single | 55 | 2 | 123ms | 0 |  |
| no7ren-0513 | ✅ | single | 55 | 2 | 121ms | 0 |  |
| WKC验活池 | ✅ | single | 45 | 4 | 91ms | 0 |  |
| WKC备线 | ✅ | single | 45 | 4 | 29ms | 0 |  |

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
