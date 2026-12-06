@echo off
chcp 936 >nul
setlocal
cd /d "%~dp0"
title 局域网供源

echo ==================================================
echo   局域网供源 - 电视上填下面打印出来的地址
echo ==================================================
echo.
echo 前提 电视和这台电脑要连同一个 WiFi 同一个路由器
echo 第一次运行 Windows 会弹防火墙提示 必须选 允许
echo.
pause
python serve.py -d "." -p 8899
echo.
echo 服务已停止
pause
