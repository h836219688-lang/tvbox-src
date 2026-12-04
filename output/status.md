# 源状态 · 2026-12-04 21:23:41

存活源 28/57 · 合并站点 1215 · 直播 112 · 解析 157 · 掉线站点 52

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
| 肥猫 | ✅ | single | 40 | 1 | 713ms | 0 |  |
| 王二小 | ✅ | single | 98 | 2 | 267ms | 0 |  |
| 老刘备 | ✅ | single | 234 | 3 | 544ms | 0 |  |
| 小马 | ✅ | single | 62 | 10 | 986ms | 0 |  |
| 4K小盒子 | ✅ | single | 53 | 2 | 166ms | 0 |  |
| 小盒子单仓 | ✅ | single | 54 | 1 | 296ms | 0 |  |
| 小盒子多仓 | ✅ | multi | 105 | 3 | 299ms | 0 |  |
| &nbsp;&nbsp;小盒子多仓/🚀小盒子 | ✅ | single | 54 | 1 | 281ms | 0 |  |
| &nbsp;&nbsp;小盒子多仓/🐔肥猫 | ❌ | ? | 0 | 0 | 2590ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;小盒子多仓/🐟 摸 鱼 | ❌ | ? | 0 | 0 | 635ms | 1 | ValueError: not a config (head='<!doctype html> <html data-d |
| &nbsp;&nbsp;小盒子多仓/🍯毒盒 | ❌ | ? | 0 | 0 | 2037ms |  | URLError: <urlopen error [Errno -5] No address associated wi |
| &nbsp;&nbsp;小盒子多仓/🍯PG线路 | ❌ | ? | 0 | 0 | 4753ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;小盒子多仓/🍯影视仓 | ❌ | ? | 0 | 0 | 2923ms |  | HTTPError: HTTP Error 401: |
| &nbsp;&nbsp;小盒子多仓/🦆神仙线路 | ❌ | ? | 0 | 0 | 2456ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;小盒子多仓/🦆俊于 | ✅ | single | 24 | 2 | 508ms | 0 |  |
| &nbsp;&nbsp;小盒子多仓/😹影视资源 | ❌ | ? | 0 | 0 | 182ms |  | ValueError: not a config (head='<!DOCTYPE html> <html><head> |
| &nbsp;&nbsp;小盒子多仓/😹玄珠 | ❌ | ? | 0 | 0 | 2455ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;小盒子多仓/😹吾爱 | ❌ | ? | 0 | 0 | 42098ms |  | URLError: <urlopen error timed out> |
| &nbsp;&nbsp;小盒子多仓/😹动漫城 | ✅ | single | 27 | 0 | 1062ms |  |  |
| 拾光多仓 | ✅ | multi | 519 | 40 | 208ms | 0 |  |
| &nbsp;&nbsp;拾光多仓/SVIP📚在线 | ✅ | single | 246 | 20 | 73ms |  |  |
| &nbsp;&nbsp;拾光多仓/备用📚在线 | ❌ | ? | 0 | 0 | 1846ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;拾光多仓/VIP📚在线 | ✅ | single | 246 | 20 | 254ms |  |  |
| &nbsp;&nbsp;拾光多仓/小米📚在线 | ❌ | ? | 0 | 0 | 2235ms |  | URLError: <urlopen error [Errno -3] Temporary failure in nam |
| &nbsp;&nbsp;拾光多仓/动漫城📚在线 | ✅ | single | 27 | 0 | 1686ms |  |  |
| &nbsp;&nbsp;拾光多仓/喵影视📚在线 | ❌ | ? | 0 | 0 | 1828ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;拾光多仓/小脑斧📚在线 | ❌ | ? | 0 | 0 | 3099ms |  | HTTPError: HTTP Error 401: |
| &nbsp;&nbsp;拾光多仓/小虎斑📚在线 | ❌ | ? | 0 | 0 | 5111ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;拾光多仓/潇洒📚在线 | ❌ | ? | 0 | 0 | 2735ms |  | HTTPError: HTTP Error 502: Bad Gateway |
| &nbsp;&nbsp;拾光多仓/肥猫📚在线 | ❌ | ? | 0 | 0 | 2230ms |  | ValueError: not a config (head='<html> <head ><style>*{margi |
| &nbsp;&nbsp;拾光多仓/欧歌📚在线 | ❌ | ? | 0 | 0 | 4698ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;拾光多仓/乐哥📚在线 | ❌ | ? | 0 | 0 | 1808ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| 挺好分享 | ✅ | multi | 48 | 7 | 1433ms | 0 |  |
| &nbsp;&nbsp;挺好分享/📛挺好分享 | ✅ | single | 48 | 7 | 1488ms | 0 |  |
| &nbsp;&nbsp;挺好分享/🍳挺好丨讴歌线路 | ❌ | ? | 0 | 0 | 5605ms | 5 | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;挺好分享/🐯小虎斑线路 | ❌ | ? | 0 | 0 | 9253ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;挺好分享/🚀One线路 | ❌ | ? | 0 | 0 | 533ms |  | ValueError: not a config (head='<!-- 512637023771 --> <!DOCT |
| &nbsp;&nbsp;挺好分享/🚀南风线路 | ❌ | ? | 0 | 0 | 2040ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;挺好分享/🚀刘伟线路 | ❌ | ? | 0 | 0 | 4696ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;挺好分享/🚀剪影线路 | ❌ | ? | 0 | 0 | 4647ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;挺好分享/🚀讴歌线路 | ❌ | ? | 0 | 0 | 442ms |  | ValueError: not a config (head='<html> <head> <meta charset= |
| &nbsp;&nbsp;挺好分享/🚀小虎斑线 | ❌ | ? | 0 | 0 | 1918ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;挺好分享/🚀小米线路 | ❌ | ? | 0 | 0 | 2207ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;挺好分享/🚀王二小线 | ❌ | ? | 0 | 0 | 1182ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;挺好分享/🚀潇洒专线 | ❌ | ? | 0 | 0 | 12368ms |  | HTTPError: HTTP Error 502: Bad Gateway |
| 科技长青 | ✅ | single | 72 | 0 | 808ms | 0 |  |
| 动漫城 | ✅ | single | 27 | 0 | 1453ms | 0 |  |
| 俊于 | ✅ | single | 24 | 2 | 1830ms | 0 |  |
| 挺好分享直链 | ✅ | single | 48 | 7 | 943ms | 0 |  |
| cluntop箱 | ✅ | single | 101 | 17 | 96ms | 0 |  |
| cluntop娱乐 | ✅ | single | 87 | 40 | 119ms | 0 |  |
| cluntop-JS | ✅ | single | 37 | 5 | 62ms | 0 |  |
| cluntop-AA | ✅ | single | 30 | 5 | 52ms | 0 |  |
| 五源v18 | ✅ | single | 55 | 2 | 52ms | 0 |  |
| no7ren-0513 | ✅ | single | 55 | 2 | 61ms | 0 |  |
| WKC验活池 | ✅ | single | 45 | 4 | 61ms | 0 |  |
| WKC备线 | ✅ | single | 45 | 4 | 13ms | 0 |  |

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
