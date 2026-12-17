# 源状态 · 2026-12-17 21:01:09

存活源 30/70 · 合并站点 1119 · 直播 58 · 解析 131 · 掉线站点 17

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

本轮自动停用 0 个 · 复活 0 个 · 当前停用 1 个

| 源 | 状态 | 类型 | 站点 | 直播 | 耗时 | 连败 | 备注 |
|---|---|---|---|---|---|---|---|
| 橘丸-幸福年年 | ✅ | single | 18 | 2 | 385ms | 0 |  |
| 橘丸-软件小哥 | ✅ | single | 126 | 1 | 738ms | 0 |  |
| 橘丸-刺桐娱乐 | ✅ | single | 27 | 0 | 573ms | 0 |  |
| 橘丸-动漫专属 | ✅ | single | 24 | 2 | 4119ms | 0 |  |
| 橘丸-俊佬在线 | ❌ | ? | 0 | 0 | 42732ms | 11 | URLError: <urlopen error timed out> |
| 橘丸-短剧频道 | ✅ | single | 88 | 7 | 307ms | 0 |  |
| 橘丸-宝盒线路2026 | ✅ | single | 43 | 1 | 311ms | 0 |  |
| 橘丸-夏夏影视 | ✅ | single | 97 | 2 | 320ms | 0 |  |
| 橘丸-王二小备用 | ✅ | single | 28 | 1 | 167ms | 0 |  |
| 橘丸-机缘巧盒凯弟1 | ✅ | single | 97 | 2 | 326ms | 0 |  |
| 橘丸-牛二线路 | ✅ | single | 62 | 10 | 583ms | 0 |  |
| 橘丸-嗷呜2线 | ✅ | single | 48 | 7 | 789ms | 0 |  |
| 橘丸-挺好分享 | ✅ | single | 97 | 2 | 276ms | 0 |  |
| 橘丸-分享者 | ✅ | single | 53 | 2 | 121ms | 0 |  |
| 橘丸-bbm.json | ✅ | single | 123 | 1 | 399ms | 0 |  |
| 橘丸-小盒子多仓（备） | ✅ | multi | 48 | 7 | 1451ms | 0 |  |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/📛挺好分享 | ✅ | single | 48 | 7 | 1114ms | 0 |  |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🍳挺好丨讴歌线路 | ❌ | ? | 0 | 0 | 5502ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🐯小虎斑线路 | ❌ | ? | 0 | 0 | 4216ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀One线路 | ❌ | ? | 0 | 0 | 1024ms |  | ValueError: not a config (head='<!-- 106832871267 --> <!DOCT |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀南风线路 | ❌ | ? | 0 | 0 | 2669ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀刘伟线路 | ❌ | ? | 0 | 0 | 4248ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀剪影线路 | ❌ | ? | 0 | 0 | 4311ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀讴歌线路 | ❌ | ? | 0 | 0 | 487ms |  | ValueError: not a config (head='<html> <head> <meta charset= |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀小虎斑线 | ❌ | ? | 0 | 0 | 2413ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀小米线路 | ❌ | ? | 0 | 0 | 2139ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀王二小线 | ❌ | ? | 0 | 0 | 424ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;橘丸-小盒子多仓（备）/🚀潇洒专线 | ❌ | ? | 0 | 0 | 2448ms |  | HTTPError: HTTP Error 404: |
| 橘丸-挺好分享多仓 | ✅ | multi | 105 | 3 | 221ms | 0 |  |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🚀小盒子 | ✅ | single | 54 | 1 | 168ms | 0 |  |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🐔肥猫 | ❌ | ? | 0 | 0 | 2612ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🐟 摸 鱼 | ❌ | ? | 0 | 0 | 529ms |  | ValueError: not a config (head='<!doctype html> <html data-d |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🍯毒盒 | ❌ | ? | 0 | 0 | 2489ms |  | URLError: <urlopen error [Errno -5] No address associated wi |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🍯PG线路 | ❌ | ? | 0 | 0 | 4579ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🍯影视仓 | ❌ | ? | 0 | 0 | 2951ms |  | HTTPError: HTTP Error 401: |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🦆神仙线路 | ❌ | ? | 0 | 0 | 5495ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-挺好分享多仓/🦆俊于 | ✅ | single | 24 | 2 | 622ms | 0 |  |
| &nbsp;&nbsp;橘丸-挺好分享多仓/😹影视资源 | ❌ | ? | 0 | 0 | 68ms |  | ValueError: not a config (head='<!DOCTYPE html> <html><head> |
| &nbsp;&nbsp;橘丸-挺好分享多仓/😹玄珠 | ❌ | ? | 0 | 0 | 2447ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;橘丸-挺好分享多仓/😹吾爱 | ❌ | ? | 0 | 0 | 42680ms |  | URLError: <urlopen error timed out> |
| &nbsp;&nbsp;橘丸-挺好分享多仓/😹动漫城 | ✅ | single | 27 | 0 | 987ms | 0 |  |
| 橘丸-小盒子多仓 | ✅ | multi | 519 | 40 | 373ms | 0 |  |
| &nbsp;&nbsp;橘丸-小盒子多仓/SVIP📚在线 | ✅ | single | 246 | 20 | 99ms |  |  |
| &nbsp;&nbsp;橘丸-小盒子多仓/备用📚在线 | ❌ | ? | 0 | 0 | 2085ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-小盒子多仓/VIP📚在线 | ✅ | single | 246 | 20 | 298ms | 0 |  |
| &nbsp;&nbsp;橘丸-小盒子多仓/小米📚在线 | ❌ | ? | 0 | 0 | 33943ms |  | URLError: <urlopen error [Errno -3] Temporary failure in nam |
| &nbsp;&nbsp;橘丸-小盒子多仓/动漫城📚在线 | ✅ | single | 27 | 0 | 14747ms | 0 |  |
| &nbsp;&nbsp;橘丸-小盒子多仓/喵影视📚在线 | ❌ | ? | 0 | 0 | 2218ms |  | HTTPError: HTTP Error 404: Not Found |
| &nbsp;&nbsp;橘丸-小盒子多仓/小脑斧📚在线 | ❌ | ? | 0 | 0 | 2871ms |  | HTTPError: HTTP Error 401: |
| &nbsp;&nbsp;橘丸-小盒子多仓/小虎斑📚在线 | ❌ | ? | 0 | 0 | 12728ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;橘丸-小盒子多仓/潇洒📚在线 | ❌ | ? | 0 | 0 | 2434ms |  | HTTPError: HTTP Error 404: |
| &nbsp;&nbsp;橘丸-小盒子多仓/肥猫📚在线 | ❌ | ? | 0 | 0 | 10323ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| &nbsp;&nbsp;橘丸-小盒子多仓/欧歌📚在线 | ❌ | ? | 0 | 0 | 4140ms |  | HTTPError: HTTP Error 403: Forbidden |
| &nbsp;&nbsp;橘丸-小盒子多仓/乐哥📚在线 | ❌ | ? | 0 | 0 | 1935ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| 橘丸-DC.txt | ✅ | multi | 106 | 6 | 108ms | 0 |  |
| &nbsp;&nbsp;橘丸-DC.txt/🚀小盒子 | ❌ | ? | 0 | 0 | 155ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬 | ❌ | ? | 0 | 0 | 672ms |  | ValueError: not a config (head='<!DOCTYPE html> <html> <head |
| &nbsp;&nbsp;橘丸-DC.txt/肥猫 | ❌ | ? | 0 | 0 | 10315ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| &nbsp;&nbsp;橘丸-DC.txt/寳盒 | ✅ | single | 77 | 1 | 41ms |  |  |
| &nbsp;&nbsp;橘丸-DC.txt/王二小 | ❌ | ? | 0 | 0 | 362ms |  | ValueError: not a config (head='<!doctype html> <html lang=" |
| &nbsp;&nbsp;橘丸-DC.txt/盒子迷 | ✅ | single | 29 | 5 | 399ms |  |  |
| &nbsp;&nbsp;橘丸-DC.txt/菜妮丝线路 | ❌ | ? | 0 | 0 | 98ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| &nbsp;&nbsp;橘丸-DC.txt/巧技 | ❌ | ? | 0 | 0 | 2163ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬2 | ❌ | ? | 0 | 0 | 678ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬3 | ❌ | ? | 0 | 0 | 560ms |  | ValueError: not a config (head='\x00\x10JFIF\x00\x01\x01\x00 |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬4 | ❌ | ? | 0 | 0 | 2757ms |  | URLError: <urlopen error [Errno -2] Name or service not know |
| &nbsp;&nbsp;橘丸-DC.txt/饭太硬5 | ❌ | ? | 0 | 0 | 415ms |  | ValueError: not a config (head='<!DOCTYPE html> <html lang=" |
| 挺好分享 | ✅ | single | 246 | 20 | 123ms | 0 |  |
| 金鱼box接口 | ✅ | single | 19 | 3 | 707ms | 0 |  |
| 小盒子4K | ✅ | single | 54 | 1 | 160ms | 0 |  |

## 已停用（连续失败达到阈值，每 24 小时复检一次）

- **橘丸-俊佬在线** — 连续 5 次失败 · URLError: <urlopen error timed out>（2026-12-09 02:21:56）
  `http://box.ufuzi.com/tv/qq/短剧频道/api.json`
