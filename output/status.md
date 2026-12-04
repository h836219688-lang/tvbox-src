# 源状态 · 2026-12-04 21:52:09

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
| 肥猫 | ✅ | single | 40 | 1 | 533ms | 0 |  |
| 王二小 | ✅ | single | 98 | 2 | 350ms | 0 |  |
| 老刘备 | ✅ | single | 234 | 3 | 439ms | 0 |  |
| 小马 | ✅ | single | 62 | 10 | 1022ms | 0 |  |
| 4K小盒子 | ✅ | single | 53 | 2 | 122ms | 0 |  |
| 小盒子单仓 | ✅ | single | 54 | 1 | 260ms | 0 |  |
| 小盒子多仓 | ✅ | multi | 105 | 3 | 255ms | 0 |  |
| &nbsp;&nbsp;小盒子多仓/🚀小盒子 | ✅ | single | 54 | 1 | 219ms | 0 |  |
| &nbsp;&nbsp;小盒子多仓/🐔肥猫 | ❌ | ? | 0 | 0 | 2435ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;小盒子多仓/🐟 摸 鱼 | ❌ | ? | 0 | 0 | 872ms | 1 | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| &nbsp;&nbsp;小盒子多仓/🍯毒盒 | ❌ | ? | 0 | 0 | 2627ms |  | URLError: <urlopen error [Errno -5] No address associated wi |
| &nbsp;&nbsp;小盒子多仓/🍯PG线路 | ❌ | ? | 0 | 0 | 4502ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;小盒子多仓/🍯影视仓 | ❌ | ? | 0 | 0 | 3039ms |  | HTTPError: HTTP Error 401: |
| &nbsp;&nbsp;小盒子多仓/🦆神仙线路 | ❌ | ? | 0 | 0 | 2976ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;小盒子多仓/🦆俊于 | ✅ | single | 24 | 2 | 617ms | 0 |  |
| &nbsp;&nbsp;小盒子多仓/😹影视资源 | ❌ | ? | 0 | 0 | 69ms |  | ValueError: not a config (head='<!DOCTYPE html> <html><head> |
| &nbsp;&nbsp;小盒子多仓/😹玄珠 | ❌ | ? | 0 | 0 | 2969ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;小盒子多仓/😹吾爱 | ❌ | ? | 0 | 0 | 42681ms |  | URLError: <urlopen error timed out> |
| &nbsp;&nbsp;小盒子多仓/😹动漫城 | ✅ | single | 27 | 0 | 730ms |  |  |
| 拾光多仓 | ✅ | multi | 519 | 40 | 503ms | 0 |  |
| &nbsp;&nbsp;拾光多仓/SVIP📚在线 | ✅ | single | 246 | 20 | 440ms |  |  |
| &nbsp;&nbsp;拾光多仓/备用📚在线 | ❌ | ? | 0 | 0 | 2031ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;拾光多仓/VIP📚在线 | ✅ | single | 246 | 20 | 393ms |  |  |
| &nbsp;&nbsp;拾光多仓/小米📚在线 | ❌ | ? | 0 | 0 | 85411ms |  | URLError: <urlopen error [Errno -3] Temporary failure in nam |
| &nbsp;&nbsp;拾光多仓/动漫城📚在线 | ✅ | single | 27 | 0 | 989ms |  |  |
| &nbsp;&nbsp;拾光多仓/喵影视📚在线 | ❌ | ? | 0 | 0 | 2272ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;拾光多仓/小脑斧📚在线 | ❌ | ? | 0 | 0 | 2983ms |  | HTTPError: HTTP Error 401: |
| &nbsp;&nbsp;拾光多仓/小虎斑📚在线 | ❌ | ? | 0 | 0 | 2589ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;拾光多仓/潇洒📚在线 | ❌ | ? | 0 | 0 | 2387ms |  | HTTPError: HTTP Error 502: Bad Gateway |
| &nbsp;&nbsp;拾光多仓/肥猫📚在线 | ❌ | ? | 0 | 0 | 1382ms |  | ValueError: not a config (head='<html> <head ><style>*{margi |
| &nbsp;&nbsp;拾光多仓/欧歌📚在线 | ❌ | ? | 0 | 0 | 4250ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;拾光多仓/乐哥📚在线 | ❌ | ? | 0 | 0 | 1938ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| 挺好分享 | ✅ | multi | 48 | 7 | 3268ms | 0 |  |
| &nbsp;&nbsp;挺好分享/📛挺好分享 | ✅ | single | 48 | 7 | 1206ms | 0 |  |
| &nbsp;&nbsp;挺好分享/🍳挺好丨讴歌线路 | ❌ | ? | 0 | 0 | 5271ms | 5 | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;挺好分享/🐯小虎斑线路 | ❌ | ? | 0 | 0 | 3957ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;挺好分享/🚀One线路 | ❌ | ? | 0 | 0 | 857ms |  | ValueError: not a config (head='<!-- 112542242126 --> <!DOCT |
| &nbsp;&nbsp;挺好分享/🚀南风线路 | ❌ | ? | 0 | 0 | 2584ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;挺好分享/🚀刘伟线路 | ❌ | ? | 0 | 0 | 4471ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;挺好分享/🚀剪影线路 | ❌ | ? | 0 | 0 | 4423ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;挺好分享/🚀讴歌线路 | ❌ | ? | 0 | 0 | 494ms |  | ValueError: not a config (head='<html> <head> <meta charset= |
| &nbsp;&nbsp;挺好分享/🚀小虎斑线 | ❌ | ? | 0 | 0 | 2420ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;挺好分享/🚀小米线路 | ❌ | ? | 0 | 0 | 2205ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;挺好分享/🚀王二小线 | ❌ | ? | 0 | 0 | 804ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;挺好分享/🚀潇洒专线 | ❌ | ? | 0 | 0 | 12471ms |  | HTTPError: HTTP Error 502: Bad Gateway |
| 科技长青 | ✅ | single | 72 | 0 | 325ms | 0 |  |
| 动漫城 | ✅ | single | 27 | 0 | 1255ms | 0 |  |
| 俊于 | ✅ | single | 24 | 2 | 1665ms | 0 |  |
| 挺好分享直链 | ✅ | single | 48 | 7 | 3429ms | 0 |  |
| cluntop箱 | ✅ | single | 101 | 17 | 77ms | 0 |  |
| cluntop娱乐 | ✅ | single | 87 | 40 | 100ms | 0 |  |
| cluntop-JS | ✅ | single | 37 | 5 | 103ms | 0 |  |
| cluntop-AA | ✅ | single | 30 | 5 | 100ms | 0 |  |
| 五源v18 | ✅ | single | 55 | 2 | 119ms | 0 |  |
| no7ren-0513 | ✅ | single | 55 | 2 | 106ms | 0 |  |
| WKC验活池 | ✅ | single | 45 | 4 | 114ms | 0 |  |
| WKC备线 | ✅ | single | 45 | 4 | 71ms | 0 |  |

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
