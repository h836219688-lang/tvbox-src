# 源状态 · 2026-12-06 19:26:24

存活源 27/67 · 合并站点 1099 · 直播 55 · 解析 129 · 掉线站点 17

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
| 幸福年年 | ✅ | single | 18 | 2 | 493ms | 0 |  |
| 软件小哥 | ✅ | single | 126 | 1 | 765ms | 0 |  |
| 刺桐娱乐 | ✅ | single | 27 | 0 | 766ms | 0 |  |
| 动漫专属 | ✅ | single | 24 | 2 | 799ms | 0 |  |
| 俊佬在线 | ❌ | ? | 0 | 0 | 42173ms | 1 | URLError: <urlopen error timed out> |
| 短剧频道 | ✅ | single | 86 | 7 | 458ms | 0 |  |
| 宝盒线路2026 | ✅ | single | 43 | 1 | 530ms | 0 |  |
| 夏夏影视 | ✅ | single | 98 | 2 | 526ms | 0 |  |
| 王二小备用 | ✅ | single | 28 | 1 | 189ms | 0 |  |
| 机缘巧盒凯弟1 | ✅ | single | 98 | 2 | 585ms | 0 |  |
| 牛二线路 | ✅ | single | 62 | 10 | 782ms | 0 |  |
| 嗷呜2线 | ✅ | single | 48 | 7 | 1375ms | 0 |  |
| 挺好分享 | ✅ | single | 98 | 2 | 399ms | 0 |  |
| 分享者 | ✅ | single | 53 | 2 | 143ms | 0 |  |
| bbm.json | ✅ | single | 123 | 1 | 482ms | 0 |  |
| 小盒子多仓（备） | ✅ | multi | 48 | 7 | 1608ms | 0 |  |
| &nbsp;&nbsp;小盒子多仓（备）/📛挺好分享 | ✅ | single | 48 | 7 | 1610ms | 0 |  |
| &nbsp;&nbsp;小盒子多仓（备）/🍳挺好丨讴歌线路 | ❌ | ? | 0 | 0 | 5968ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;小盒子多仓（备）/🐯小虎斑线路 | ❌ | ? | 0 | 0 | 5559ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;小盒子多仓（备）/🚀One线路 | ❌ | ? | 0 | 0 | 768ms |  | ValueError: not a config (head='<!-- 916353889423 --> <!DOCT |
| &nbsp;&nbsp;小盒子多仓（备）/🚀南风线路 | ❌ | ? | 0 | 0 | 2552ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;小盒子多仓（备）/🚀刘伟线路 | ❌ | ? | 0 | 0 | 5257ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;小盒子多仓（备）/🚀剪影线路 | ❌ | ? | 0 | 0 | 5349ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;小盒子多仓（备）/🚀讴歌线路 | ❌ | ? | 0 | 0 | 433ms |  | ValueError: not a config (head='<html> <head> <meta charset= |
| &nbsp;&nbsp;小盒子多仓（备）/🚀小虎斑线 | ❌ | ? | 0 | 0 | 2464ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;小盒子多仓（备）/🚀小米线路 | ❌ | ? | 0 | 0 | 2478ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;小盒子多仓（备）/🚀王二小线 | ❌ | ? | 0 | 0 | 796ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;小盒子多仓（备）/🚀潇洒专线 | ❌ | ? | 0 | 0 | 22812ms |  | HTTPError: HTTP Error 502: Bad Gateway |
| 挺好分享多仓 | ✅ | multi | 105 | 3 | 278ms | 0 |  |
| &nbsp;&nbsp;挺好分享多仓/🚀小盒子 | ✅ | single | 54 | 1 | 296ms |  |  |
| &nbsp;&nbsp;挺好分享多仓/🐔肥猫 | ❌ | ? | 0 | 0 | 2809ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;挺好分享多仓/🐟 摸 鱼 | ❌ | ? | 0 | 0 | 1060ms |  | ValueError: not a config (head='<!doctype html> <html data-d |
| &nbsp;&nbsp;挺好分享多仓/🍯毒盒 | ❌ | ? | 0 | 0 | 2725ms |  | URLError: <urlopen error [Errno -5] No address associated wi |
| &nbsp;&nbsp;挺好分享多仓/🍯PG线路 | ❌ | ? | 0 | 0 | 5464ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;挺好分享多仓/🍯影视仓 | ❌ | ? | 0 | 0 | 3508ms |  | HTTPError: HTTP Error 401: |
| &nbsp;&nbsp;挺好分享多仓/🦆神仙线路 | ❌ | ? | 0 | 0 | 3204ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;挺好分享多仓/🦆俊于 | ✅ | single | 24 | 2 | 762ms | 0 |  |
| &nbsp;&nbsp;挺好分享多仓/😹影视资源 | ❌ | ? | 0 | 0 | 225ms |  | ValueError: not a config (head='<!DOCTYPE html> <html><head> |
| &nbsp;&nbsp;挺好分享多仓/😹玄珠 | ❌ | ? | 0 | 0 | 2515ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;挺好分享多仓/😹吾爱 | ❌ | ? | 0 | 0 | 43202ms |  | URLError: <urlopen error timed out> |
| &nbsp;&nbsp;挺好分享多仓/😹动漫城 | ✅ | single | 27 | 0 | 848ms | 0 |  |
| 小盒子多仓 | ✅ | multi | 519 | 40 | 631ms | 0 |  |
| &nbsp;&nbsp;小盒子多仓/SVIP📚在线 | ✅ | single | 246 | 20 | 103ms |  |  |
| &nbsp;&nbsp;小盒子多仓/备用📚在线 | ❌ | ? | 0 | 0 | 2067ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;小盒子多仓/VIP📚在线 | ✅ | single | 246 | 20 | 77ms |  |  |
| &nbsp;&nbsp;小盒子多仓/小米📚在线 | ❌ | ? | 0 | 0 | 41839ms |  | URLError: <urlopen error [Errno -3] Temporary failure in nam |
| &nbsp;&nbsp;小盒子多仓/动漫城📚在线 | ✅ | single | 27 | 0 | 1429ms | 0 |  |
| &nbsp;&nbsp;小盒子多仓/喵影视📚在线 | ❌ | ? | 0 | 0 | 1858ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;小盒子多仓/小脑斧📚在线 | ❌ | ? | 0 | 0 | 3896ms |  | HTTPError: HTTP Error 401: |
| &nbsp;&nbsp;小盒子多仓/小虎斑📚在线 | ❌ | ? | 0 | 0 | 3094ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;小盒子多仓/潇洒📚在线 | ❌ | ? | 0 | 0 | 2823ms |  | HTTPError: HTTP Error 502: Bad Gateway |
| &nbsp;&nbsp;小盒子多仓/肥猫📚在线 | ❌ | ? | 0 | 0 | 561ms |  | ValueError: not a config (head='<html> <head ><style>*{margi |
| &nbsp;&nbsp;小盒子多仓/欧歌📚在线 | ❌ | ? | 0 | 0 | 4694ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;小盒子多仓/乐哥📚在线 | ❌ | ? | 0 | 0 | 1871ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| DC.txt | ✅ | multi | 106 | 6 | 128ms | 0 |  |
| &nbsp;&nbsp;DC.txt/🚀小盒子 | ❌ | ? | 0 | 0 | 226ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| &nbsp;&nbsp;DC.txt/饭太硬 | ❌ | ? | 0 | 0 | 1146ms |  | ValueError: not a config (head='<!DOCTYPE html> <html> <head |
| &nbsp;&nbsp;DC.txt/肥猫 | ❌ | ? | 0 | 0 | 547ms |  | ValueError: not a config (head='<html> <head ><style>*{margi |
| &nbsp;&nbsp;DC.txt/寳盒 | ✅ | single | 77 | 1 | 46ms |  |  |
| &nbsp;&nbsp;DC.txt/王二小 | ❌ | ? | 0 | 0 | 7838ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;DC.txt/盒子迷 | ✅ | single | 29 | 5 | 579ms |  |  |
| &nbsp;&nbsp;DC.txt/菜妮丝线路 | ❌ | ? | 0 | 0 | 100ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| &nbsp;&nbsp;DC.txt/巧技 | ❌ | ? | 0 | 0 | 2049ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;DC.txt/饭太硬2 | ❌ | ? | 0 | 0 | 1322ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| &nbsp;&nbsp;DC.txt/饭太硬3 | ❌ | ? | 0 | 0 | 1096ms |  | ValueError: not a config (head='\x00\x10JFIF\x00\x01\x01\x00 |
| &nbsp;&nbsp;DC.txt/饭太硬4 | ❌ | ? | 0 | 0 | 2394ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;DC.txt/饭太硬5 | ❌ | ? | 0 | 0 | 885ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
