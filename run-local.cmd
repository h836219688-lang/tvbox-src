@echo off
chcp 936 >nul
setlocal enabledelayedexpansion
cd /d "%~dp0"

set REPO=h836219688-lang/tvbox-src
set PYTHONIOENCODING=gbk
if not exist logs mkdir logs
set LOG=logs\tvbox.log

echo. >> "%LOG%"
echo ===== %date% %time% 开始 ===== >> "%LOG%"

git config core.autocrlf false

echo [1/3] 聚合 >> "%LOG%"
python scripts\aggregate.py -c config\sources.json -o output --jobs 24 --probe-sites --probe-timeout 5 --max-sites 2000 --no-proxy --fail-threshold 5 --retry-disabled 24 >> "%LOG%" 2>&1
if errorlevel 1 echo   [!] 聚合返回非 0 >> "%LOG%"

echo [1.5] 生成精简版 >> "%LOG%"
python scripts\build_lite.py -i output\single.json -o output\single-lite.json --max 300 --jobs 32 --timeout 6 >> "%LOG%" 2>&1
if errorlevel 1 echo   [!] 精简版生成失败 >> "%LOG%"

echo [1.6] 过滤成人内容 >> "%LOG%"
python scripts\filter_adult.py output\single.json output\single-lite.json --timeout 7 --jobs 24 >> "%LOG%" 2>&1
if errorlevel 1 echo   [!] 过滤失败 >> "%LOG%"

echo [2/3] 提交 >> "%LOG%"
rem 每轮重试都重新拉一次远端：Actions 可能同时在推，只重推必然一直失败
for /l %%i in (1,1,4) do (
  git fetch -q origin main
  git reset --soft origin/main
  git add output config
  git diff --cached --quiet
  if not errorlevel 1 goto :pushed
  git commit -q -m "chore: refresh (local)"
  git push -q origin main
  if not errorlevel 1 goto :pushed
  echo   推送被拒 第 %%i 次 10 秒后重试 >> "%LOG%"
  timeout /t 10 >nul
)
echo   [!] 推送多次失败 检查网络或凭证 >> "%LOG%"

:pushed
echo [3/3] 清 CDN 缓存 >> "%LOG%"
for %%f in (single-lite.json single.json multi.json status.json status.md) do curl -s -o nul --max-time 45 "https://purge.jsdelivr.net/gh/%REPO%@main/output/%%f"

echo ===== %date% %time% 结束 ===== >> "%LOG%"
endlocal
