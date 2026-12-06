# 源状态 · 2026-12-07 04:30:24

存活源 27/67 · 合并站点 1101 · 直播 55 · 解析 129 · 掉线站点 15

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
| 橘丸-幸福年年 | ✅ | single | 18 | 2 | 414ms | 0 |  |
| 橘丸-软件小哥 | ✅ | single | 126 | 1 | 764ms | 0 |  |
| 橘丸-刺桐娱乐 | ✅ | single | 27 | 0 | 667ms | 0 |  |
| 橘丸-动漫专属 | ✅ | single | 24 | 2 | 529ms | 0 |  |
| 橘丸-俊佬在线 | ❌ | ? | 0 | 0 | 41848ms | 2 | URLError: <urlopen error timed out> |
| 橘丸-短剧频道 | ✅ | single | 86 | 7 | 513ms | 0 |  |
| 橘丸-宝盒线路2026 | ✅ | single | 43 | 1 | 250ms | 0 |  |
| 橘丸-夏夏影视 | ✅ | single | 98 | 2 | 655ms | 0 |  |
| 橘丸-王二小备用 | ✅ | single | 28 | 1 | 86ms | 0 |  |
| 橘丸-机缘巧盒凯弟1 | ✅ | single | 98 | 2 | 236ms | 0 |  |
| 橘丸-牛二线路 | ✅ | single | 62 | 10 | 724ms | 0 |  |
| 橘丸-嗷呜2线 | ✅ | single | 48 | 7 | 1019ms | 0 |  |
| 橘丸-挺好分享 | ✅ | single | 98 | 2 | 281ms | 0 |  |
| 橘丸-分享者 | ✅ | single | 53 | 2 | 138ms | 0 |  |
| 橘丸-bbm.json | ✅ | single | 123 | 1 | 388ms | 0 |  |
| 橘丸-小盒子多仓（备） | ✅ | multi | 48 | 7 | 1195ms | 0 |  |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/📛挺好分享 | ✅ | single | 48 | 7 | 947ms | 0 |  |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🍳挺好丨讴歌线路 | ❌ | ? | 0 | 0 | 6350ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🐯小虎斑线路 | ❌ | ? | 0 | 0 | 1868ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀One线路 | ❌ | ? | 0 | 0 | 428ms |  | ValueError: not a config (head='<!-- 265836062001 --> <!DOCT |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀南风线路 | ❌ | ? | 0 | 0 | 1805ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀刘伟线路 | ❌ | ? | 0 | 0 | 4823ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀剪影线路 | ❌ | ? | 0 | 0 | 4709ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀讴歌线路 | ❌ | ? | 0 | 0 | 442ms |  | ValueError: not a config (head='<html> <head> <meta charset= |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀小虎斑线 | ❌ | ? | 0 | 0 | 2097ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀小米线路 | ❌ | ? | 0 | 0 | 2195ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀王二小线 | ❌ | ? | 0 | 0 | 930ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀潇洒专线 | ❌ | ? | 0 | 0 | 12372ms |  | HTTPError: HTTP Error 502: Bad Gateway |
| 橘丸-挺好分享多仓 | ✅ | multi | 105 | 3 | 278ms | 0 |  |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🚀小盒子 | ✅ | single | 54 | 1 | 277ms |  |  |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🐔肥猫 | ❌ | ? | 0 | 0 | 2589ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🐟 摸 鱼 | ❌ | ? | 0 | 0 | 458ms |  | ValueError: not a config (head='<!doctype html> <html data-d |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🍯毒盒 | ❌ | ? | 0 | 0 | 1805ms |  | URLError: <urlopen error [Errno -5] No address associated wi |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🍯PG线路 | ❌ | ? | 0 | 0 | 4646ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🍯影视仓 | ❌ | ? | 0 | 0 | 2671ms |  | HTTPError: HTTP Error 401: |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🦆神仙线路 | ❌ | ? | 0 | 0 | 2082ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🦆俊于 | ✅ | single | 24 | 2 | 513ms | 0 |  |
| &nbsp;&nbsp;橘丸-挺好分享多仓/😹影视资源 | ❌ | ? | 0 | 0 | 185ms |  | ValueError: not a config (head='<!DOCTYPE html> <html><head> |
| &nbsp;&nbsp;橘丸-挺好分享多仓/😹玄珠 | ❌ | ? | 0 | 0 | 2134ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;橘丸-挺好分享多仓/😹吾爱 | ❌ | ? | 0 | 0 | 42110ms |  | URLError: <urlopen error timed out> |
| &nbsp;&nbsp;橘丸-挺好分享多仓/😹动漫城 | ✅ | single | 27 | 0 | 651ms | 0 |  |
| 橘丸-小盒子多仓 | ✅ | multi | 519 | 40 | 169ms | 0 |  |
| &nbsp;&nbsp;橘丸-小盒子多仓/SVIP📚在线 | ✅ | single | 246 | 20 | 60ms |  |  |
| &nbsp;&nbsp;橘丸-小盒子多仓/备用📚在线 | ❌ | ? | 0 | 0 | 1806ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-小盒子多仓/VIP📚在线 | ✅ | single | 246 | 20 | 63ms |  |  |
| &nbsp;&nbsp;橘丸-小盒子多仓/小米📚在线 | ❌ | ? | 0 | 0 | 2257ms |  | URLError: <urlopen error [Errno -3] Temporary failure in nam |
| &nbsp;&nbsp;橘丸-小盒子多仓/动漫城📚在线 | ✅ | single | 27 | 0 | 650ms | 0 |  |
| &nbsp;&nbsp;橘丸-小盒子多仓/喵影视📚在线 | ❌ | ? | 0 | 0 | 2054ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;橘丸-小盒子多仓/小脑斧📚在线 | ❌ | ? | 0 | 0 | 3035ms |  | HTTPError: HTTP Error 401: |
| &nbsp;&nbsp;橘丸-小盒子多仓/小虎斑📚在线 | ❌ | ? | 0 | 0 | 1899ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;橘丸-小盒子多仓/潇洒📚在线 | ❌ | ? | 0 | 0 | 2488ms |  | HTTPError: HTTP Error 502: Bad Gateway |
| &nbsp;&nbsp;橘丸-小盒子多仓/肥猫📚在线 | ❌ | ? | 0 | 0 | 524ms |  | ValueError: not a config (head='<html> <head ><style>*{margi |
| &nbsp;&nbsp;橘丸-小盒子多仓/欧歌📚在线 | ❌ | ? | 0 | 0 | 4687ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;橘丸-小盒子多仓/乐哥📚在线 | ❌ | ? | 0 | 0 | 1807ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| 橘丸-DC.txt | ✅ | multi | 106 | 6 | 137ms | 0 |  |
| &nbsp;&nbsp;橘丸-DC.txt/🚀小盒子 | ❌ | ? | 0 | 0 | 242ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬 | ❌ | ? | 0 | 0 | 1049ms |  | ValueError: not a config (head='<!DOCTYPE html> <html> <head |
| &nbsp;&nbsp;橘丸-DC.txt/肥猫 | ❌ | ? | 0 | 0 | 567ms |  | ValueError: not a config (head='<html> <head ><style>*{margi |
| &nbsp;&nbsp;橘丸-DC.txt/寳盒 | ✅ | single | 77 | 1 | 72ms |  |  |
| &nbsp;&nbsp;橘丸-DC.txt/王二小 | ❌ | ? | 0 | 0 | 928ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;橘丸-DC.txt/盒子迷 | ✅ | single | 29 | 5 | 204ms |  |  |
| &nbsp;&nbsp;橘丸-DC.txt/菜妮丝线路 | ❌ | ? | 0 | 0 | 277ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| &nbsp;&nbsp;橘丸-DC.txt/巧技 | ❌ | ? | 0 | 0 | 2117ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬2 | ❌ | ? | 0 | 0 | 392ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬3 | ❌ | ? | 0 | 0 | 2131ms |  | ValueError: not a config (head='\x00\x10JFIF\x00\x01\x01\x00 |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬4 | ❌ | ? | 0 | 0 | 1822ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬5 | ❌ | ? | 0 | 0 | 356ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
