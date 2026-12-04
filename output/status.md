# 源状态 · 2026-12-04 21:21:45

存活源 22/45 · 合并站点 1111 · 直播 110 · 解析 143 · 掉线站点 49

## 配置地址（内容完全一致，国内哪条通用哪条）

**精简版** — 89 个实测直连站，开 App 最快，电视端推荐这个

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
| 肥猫 | ✅ | single | 40 | 1 | 187ms | 0 |  |
| 王二小 | ✅ | single | 98 | 2 | 1571ms | 0 |  |
| 老刘备 | ✅ | single | 234 | 3 | 1471ms | 0 |  |
| 小马 | ✅ | single | 62 | 10 | 154ms | 0 |  |
| 4K小盒子 | ❌ | ? | 0 | 0 | 6885ms | 1 | RemoteDisconnected: Remote end closed connection without res |
| 小盒子单仓 | ❌ | ? | 0 | 0 | 6884ms | 1 | RemoteDisconnected: Remote end closed connection without res |
| 小盒子多仓 | ❌ | ? | 0 | 0 | 6832ms | 1 | RemoteDisconnected: Remote end closed connection without res |
| 拾光多仓 | ✅ | multi | 519 | 40 | 904ms | 0 |  |
| &nbsp;&nbsp;拾光多仓/SVIP📚在线 | ✅ | single | 246 | 20 | 821ms |  |  |
| &nbsp;&nbsp;拾光多仓/备用📚在线 | ❌ | ? | 0 | 0 | 13073ms |  | URLError: <urlopen error Tunnel connection failed: 502 Bad G |
| &nbsp;&nbsp;拾光多仓/VIP📚在线 | ✅ | single | 246 | 20 | 1073ms |  |  |
| &nbsp;&nbsp;拾光多仓/小米📚在线 | ❌ | ? | 0 | 0 | 13063ms |  | HTTPError: HTTP Error 502: Bad Gateway |
| &nbsp;&nbsp;拾光多仓/动漫城📚在线 | ✅ | single | 27 | 0 | 142ms |  |  |
| &nbsp;&nbsp;拾光多仓/喵影视📚在线 | ❌ | ? | 0 | 0 | 3264ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;拾光多仓/小脑斧📚在线 | ❌ | ? | 0 | 0 | 2461ms |  | HTTPError: HTTP Error 401: |
| &nbsp;&nbsp;拾光多仓/小虎斑📚在线 | ❌ | ? | 0 | 0 | 7260ms |  | RemoteDisconnected: Remote end closed connection without res |
| &nbsp;&nbsp;拾光多仓/潇洒📚在线 | ❌ | ? | 0 | 0 | 2158ms |  | HTTPError: HTTP Error 404: |
| &nbsp;&nbsp;拾光多仓/肥猫📚在线 | ❌ | ? | 0 | 0 | 24664ms |  | ValueError: not a config (head='<html> <head ><style>*{margi |
| &nbsp;&nbsp;拾光多仓/欧歌📚在线 | ❌ | ? | 0 | 0 | 6479ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;拾光多仓/乐哥📚在线 | ❌ | ? | 0 | 0 | 13078ms |  | URLError: <urlopen error Tunnel connection failed: 502 Bad G |
| 挺好分享 | ✅ | multi | 48 | 7 | 497ms | 0 |  |
| &nbsp;&nbsp;挺好分享/📛挺好分享 | ✅ | single | 48 | 7 | 198ms | 0 |  |
| &nbsp;&nbsp;挺好分享/🍳挺好丨讴歌线路 | ❌ | ? | 0 | 0 | 8055ms | 5 | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;挺好分享/🐯小虎斑线路 | ❌ | ? | 0 | 0 | 6764ms |  | RemoteDisconnected: Remote end closed connection without res |
| &nbsp;&nbsp;挺好分享/🚀One线路 | ❌ | ? | 0 | 0 | 2498ms |  | ValueError: not a config (head='<!-- 117092334788 --> <!DOCT |
| &nbsp;&nbsp;挺好分享/🚀南风线路 | ❌ | ? | 0 | 0 | 21881ms |  | URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] |
| &nbsp;&nbsp;挺好分享/🚀刘伟线路 | ❌ | ? | 0 | 0 | 498ms |  | ValueError: not a config (head='<!DOCTYPE html> <html class= |
| &nbsp;&nbsp;挺好分享/🚀剪影线路 | ❌ | ? | 0 | 0 | 343ms |  | ValueError: not a config (head='<!DOCTYPE html> <html class= |
| &nbsp;&nbsp;挺好分享/🚀讴歌线路 | ❌ | ? | 0 | 0 | 487ms |  | ValueError: not a config (head='<html> <head> <meta charset= |
| &nbsp;&nbsp;挺好分享/🚀小虎斑线 | ❌ | ? | 0 | 0 | 13067ms |  | URLError: <urlopen error Tunnel connection failed: 502 Bad G |
| &nbsp;&nbsp;挺好分享/🚀小米线路 | ❌ | ? | 0 | 0 | 16980ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;挺好分享/🚀王二小线 | ❌ | ? | 0 | 0 | 7017ms |  | RemoteDisconnected: Remote end closed connection without res |
| &nbsp;&nbsp;挺好分享/🚀潇洒专线 | ❌ | ? | 0 | 0 | 2119ms |  | HTTPError: HTTP Error 404: |
| 科技长青 | ✅ | single | 72 | 0 | 159ms | 0 |  |
| 动漫城 | ✅ | single | 27 | 0 | 257ms | 0 |  |
| 俊于 | ✅ | single | 24 | 2 | 99ms | 0 |  |
| 挺好分享直链 | ✅ | single | 48 | 7 | 195ms | 0 |  |
| cluntop箱 | ✅ | single | 101 | 17 | 1064ms | 0 |  |
| cluntop娱乐 | ✅ | single | 87 | 40 | 405ms | 0 |  |
| cluntop-JS | ✅ | single | 37 | 5 | 645ms | 0 |  |
| cluntop-AA | ✅ | single | 30 | 5 | 861ms | 0 |  |
| 五源v18 | ✅ | single | 55 | 2 | 1208ms | 0 |  |
| no7ren-0513 | ✅ | single | 55 | 2 | 669ms | 0 |  |
| WKC验活池 | ✅ | single | 45 | 4 | 1090ms | 0 |  |
| WKC备线 | ✅ | single | 45 | 4 | 953ms | 0 |  |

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
