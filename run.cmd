@echo off
chcp 65001 >nul
cd /d "%~dp0"
title TVBox 源聚合 + 电视供源
echo.
echo ===== 1/2 聚合源（约 1 分钟）=====
python scripts\aggregate.py -c config\sources.json -o output --jobs 24 --probe-sites --probe-timeout 5 --max-sites 1500
if errorlevel 1 (
  echo.
  echo 聚合失败，先看上面的报错。常见原因：没装 Python，或网络全断。
  pause
  exit /b 1
)
echo.
echo ===== 2/2 起局域网服务，电视填配置地址 =====
python serve.py -d output -p 8899
pause
