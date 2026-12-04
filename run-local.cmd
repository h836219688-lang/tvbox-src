@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion
cd /d "%~dp0"

set REPO=h836219688-lang/tvbox-src
for /f %%i in ('powershell -NoProfile -Command "Get-Date -Format yyyyMMdd_HHmm"') do set STAMP=%%i
if not exist logs mkdir logs
set LOG=logs\tvbox.log

echo. >> "%LOG%"
echo ===== %STAMP% 开始 ===== >> "%LOG%"

rem Windows 换行符会让 output/*.json 每轮都变，先关掉自动转换
git config core.autocrlf false

rem 与远端对齐：工作区当唯一真相，避免和 GitHub Actions 撞车
git fetch -q origin main
git reset --soft origin/main

echo [1/3] 聚合 >> "%LOG%"
python scripts\aggregate.py -c config\sources.json -o output ^
  --jobs 24 --probe-sites --probe-timeout 5 --max-sites 2000 ^
  --no-proxy --fail-threshold 5 --retry-disabled 24 >> "%LOG%" 2>&1
if errorlevel 1 echo   [!] 聚合返回非 0 >> "%LOG%"

echo [2/3] 提交 >> "%LOG%"
git add output config
git diff --cached --quiet
if errorlevel 1 (
  git commit -q -m "chore: refresh (local) %STAMP%"
  for /l %%i in (1,1,3) do (
    git push -q origin main
    if not errorlevel 1 goto :purged
    echo   推送被拒，8 秒后重试 %%i >> "%LOG%"
    timeout /t 8 >nul
  )
  echo   [!] 三次推送都失败 >> "%LOG%"
) else (
  echo   无变化，跳过 >> "%LOG%"
)

:purged
echo [3/3] 清 CDN 缓存 >> "%LOG%"
for %%f in (single.json multi.json status.json status.md) do (
  curl -s -o nul --max-time 45 "https://purge.jsdelivr.net/gh/%REPO%@main/output/%%f"
)

echo ===== %STAMP% 结束 ===== >> "%LOG%"
endlocal
