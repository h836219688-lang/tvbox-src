# 源状态 · 2026-12-07 16:05:37

存活源 29/68 · 合并站点 1100 · 直播 55 · 解析 129 · 掉线站点 16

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

| 源 | 状态 | 类型 | 站点 | 直播 | 耗时 | 连败 | 备注 |
|---|---|---|---|---|---|---|---|
| 橘丸-幸福年年 | ✅ | single | 18 | 2 | 439ms | 0 |  |
| 橘丸-软件小哥 | ✅ | single | 126 | 1 | 988ms | 0 |  |
| 橘丸-刺桐娱乐 | ✅ | single | 27 | 0 | 711ms | 0 |  |
| 橘丸-动漫专属 | ✅ | single | 24 | 2 | 523ms | 0 |  |
| 橘丸-俊佬在线 | ❌ | ? | 0 | 0 | 41841ms | 3 | URLError: <urlopen error timed out> |
| 橘丸-短剧频道 | ✅ | single | 86 | 7 | 487ms | 0 |  |
| 橘丸-宝盒线路2026 | ✅ | single | 43 | 1 | 245ms | 0 |  |
| 橘丸-夏夏影视 | ✅ | single | 98 | 2 | 379ms | 0 |  |
| 橘丸-王二小备用 | ✅ | single | 28 | 1 | 169ms | 0 |  |
| 橘丸-机缘巧盒凯弟1 | ✅ | single | 98 | 2 | 303ms | 0 |  |
| 橘丸-牛二线路 | ✅ | single | 62 | 10 | 818ms | 0 |  |
| 橘丸-嗷呜2线 | ✅ | single | 48 | 7 | 930ms | 0 |  |
| 橘丸-挺好分享 | ✅ | single | 98 | 2 | 343ms | 0 |  |
| 橘丸-分享者 | ✅ | single | 53 | 2 | 138ms | 0 |  |
| 橘丸-bbm.json | ✅ | single | 123 | 1 | 1475ms | 0 |  |
| 橘丸-小盒子多仓（备） | ✅ | multi | 48 | 7 | 1243ms | 0 |  |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/📛挺好分享 | ✅ | single | 48 | 7 | 935ms | 0 |  |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🍳挺好丨讴歌线路 | ❌ | ? | 0 | 0 | 5350ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🐯小虎斑线路 | ❌ | ? | 0 | 0 | 3952ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀One线路 | ❌ | ? | 0 | 0 | 402ms |  | ValueError: not a config (head='<!-- 535547635776 --> <!DOCT |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀南风线路 | ❌ | ? | 0 | 0 | 1805ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀刘伟线路 | ❌ | ? | 0 | 0 | 4718ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀剪影线路 | ❌ | ? | 0 | 0 | 6105ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀讴歌线路 | ❌ | ? | 0 | 0 | 441ms |  | ValueError: not a config (head='<html> <head> <meta charset= |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀小虎斑线 | ❌ | ? | 0 | 0 | 2056ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀小米线路 | ❌ | ? | 0 | 0 | 2369ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀王二小线 | ❌ | ? | 0 | 0 | 1101ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀潇洒专线 | ❌ | ? | 0 | 0 | 22503ms |  | HTTPError: HTTP Error 502: Bad Gateway |
| 橘丸-挺好分享多仓 | ✅ | multi | 105 | 3 | 295ms | 0 |  |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🚀小盒子 | ✅ | single | 54 | 1 | 282ms |  |  |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🐔肥猫 | ❌ | ? | 0 | 0 | 2621ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🐟 摸 鱼 | ❌ | ? | 0 | 0 | 475ms |  | ValueError: not a config (head='<!doctype html> <html data-d |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🍯毒盒 | ❌ | ? | 0 | 0 | 1805ms |  | URLError: <urlopen error [Errno -5] No address associated wi |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🍯PG线路 | ❌ | ? | 0 | 0 | 4734ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🍯影视仓 | ❌ | ? | 0 | 0 | 2666ms |  | HTTPError: HTTP Error 401: |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🦆神仙线路 | ❌ | ? | 0 | 0 | 2090ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🦆俊于 | ✅ | single | 24 | 2 | 507ms | 0 |  |
| &nbsp;&nbsp;橘丸-挺好分享多仓/😹影视资源 | ❌ | ? | 0 | 0 | 183ms |  | ValueError: not a config (head='<!DOCTYPE html> <html><head> |
| &nbsp;&nbsp;橘丸-挺好分享多仓/😹玄珠 | ❌ | ? | 0 | 0 | 2137ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;橘丸-挺好分享多仓/😹吾爱 | ❌ | ? | 0 | 0 | 42065ms |  | URLError: <urlopen error timed out> |
| &nbsp;&nbsp;橘丸-挺好分享多仓/😹动漫城 | ✅ | single | 27 | 0 | 702ms | 0 |  |
| 橘丸-小盒子多仓 | ✅ | multi | 519 | 40 | 172ms | 0 |  |
| &nbsp;&nbsp;橘丸-小盒子多仓/SVIP📚在线 | ✅ | single | 246 | 20 | 51ms |  |  |
| &nbsp;&nbsp;橘丸-小盒子多仓/备用📚在线 | ❌ | ? | 0 | 0 | 1804ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-小盒子多仓/VIP📚在线 | ✅ | single | 246 | 20 | 18ms | 0 |  |
| &nbsp;&nbsp;橘丸-小盒子多仓/小米📚在线 | ❌ | ? | 0 | 0 | 2202ms |  | URLError: <urlopen error [Errno -3] Temporary failure in nam |
| &nbsp;&nbsp;橘丸-小盒子多仓/动漫城📚在线 | ✅ | single | 27 | 0 | 646ms | 0 |  |
| &nbsp;&nbsp;橘丸-小盒子多仓/喵影视📚在线 | ❌ | ? | 0 | 0 | 1830ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;橘丸-小盒子多仓/小脑斧📚在线 | ❌ | ? | 0 | 0 | 2891ms |  | HTTPError: HTTP Error 401: |
| &nbsp;&nbsp;橘丸-小盒子多仓/小虎斑📚在线 | ❌ | ? | 0 | 0 | 2883ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;橘丸-小盒子多仓/潇洒📚在线 | ❌ | ? | 0 | 0 | 12553ms |  | HTTPError: HTTP Error 502: Bad Gateway |
| &nbsp;&nbsp;橘丸-小盒子多仓/肥猫📚在线 | ❌ | ? | 0 | 0 | 516ms |  | ValueError: not a config (head='<html> <head ><style>*{margi |
| &nbsp;&nbsp;橘丸-小盒子多仓/欧歌📚在线 | ❌ | ? | 0 | 0 | 4692ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;橘丸-小盒子多仓/乐哥📚在线 | ❌ | ? | 0 | 0 | 1807ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| 橘丸-DC.txt | ✅ | multi | 204 | 8 | 139ms | 0 |  |
| &nbsp;&nbsp;橘丸-DC.txt/🚀小盒子 | ❌ | ? | 0 | 0 | 222ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬 | ❌ | ? | 0 | 0 | 1217ms |  | ValueError: not a config (head='<!DOCTYPE html> <html> <head |
| &nbsp;&nbsp;橘丸-DC.txt/肥猫 | ❌ | ? | 0 | 0 | 566ms |  | ValueError: not a config (head='<html> <head ><style>*{margi |
| &nbsp;&nbsp;橘丸-DC.txt/寳盒 | ✅ | single | 77 | 1 | 41ms |  |  |
| &nbsp;&nbsp;橘丸-DC.txt/王二小 | ✅ | single | 98 | 2 | 16942ms |  |  |
| &nbsp;&nbsp;橘丸-DC.txt/盒子迷 | ✅ | single | 29 | 5 | 345ms |  |  |
| &nbsp;&nbsp;橘丸-DC.txt/菜妮丝线路 | ❌ | ? | 0 | 0 | 271ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| &nbsp;&nbsp;橘丸-DC.txt/巧技 | ❌ | ? | 0 | 0 | 2100ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬2 | ❌ | ? | 0 | 0 | 428ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬3 | ❌ | ? | 0 | 0 | 572ms |  | ValueError: not a config (head='\x00\x10JFIF\x00\x01\x01\x00 |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬4 | ❌ | ? | 0 | 0 | 1819ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬5 | ❌ | ? | 0 | 0 | 549ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| 挺好分享 | ✅ | single | 246 | 20 | 41ms | 0 |  |
