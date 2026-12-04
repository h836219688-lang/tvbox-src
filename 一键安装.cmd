@echo off
chcp 936 >nul
setlocal
cd /d "%~dp0"
title TVBox 源聚合 - 一键安装

echo ==================================================
echo    TVBox 源聚合  -  一键安装  笔记本版
echo ==================================================
echo.

where python >nul 2>nul
if errorlevel 1 goto :nopython
for /f "delims=" %%v in ('python --version 2^>^&1') do echo [OK] %%v

where git >nul 2>nul
if errorlevel 1 goto :nogit
for /f "delims=" %%v in ('git --version') do echo [OK] %%v
goto :run

:nopython
echo [X] 没找到 Python。
echo     先装 Python 3.8 以上，安装时务必勾选 Add python.exe to PATH
echo     网址 https://www.python.org/downloads/windows/
start "" https://www.python.org/downloads/windows/
pause
exit /b 1

:nogit
echo [X] 没找到 git。
echo     先装 git，一路默认下一步即可
echo     网址 https://git-scm.com/download/win
start "" https://git-scm.com/download/win
pause
exit /b 1

:run
echo.
echo ---------- 第 1 步 先跑一次 确认能出数据 ----------
echo      第一次会弹 GitHub 登录窗 登录一次以后永久记住
echo.
call "%~dp0run-local.cmd"
if errorlevel 1 echo [!] 这一步有报错 稍后看 logs\tvbox.log

echo.
if /i "%~1"=="--no-schedule" goto :power
echo ---------- 第 2 步 设为每 6 小时自动跑 ----------
schtasks /Create /TN "TVBox源聚合" /TR "\"%~dp0run-local.cmd\"" /SC HOURLY /MO 6 /RL HIGHEST /F
if errorlevel 1 goto :taskfail
echo [OK] 已创建定时任务 TVBox源聚合
echo      查看 schtasks /Query /TN "TVBox源聚合"
echo      删除 schtasks /Delete /TN "TVBox源聚合" /F
goto :power
:taskfail
echo [!] 定时任务没建成 请右键本文件 以管理员身份运行 再试一次

:power
echo.
echo ---------- 第 3 步 插电时不合盖休眠 不自动睡眠 ----------
powercfg /change standby-timeout-ac 0 >nul 2>nul
powercfg /change hibernate-timeout-ac 0 >nul 2>nul
powercfg /change monitor-timeout-ac 10 >nul 2>nul
powercfg /setacvalueindex SCHEME_CURRENT 4f971e89-eebd-4455-a8de-9e59040e7347 5ca83367-6e45-459f-a27b-476b1d01c936 0 >nul 2>nul
powercfg /setactive SCHEME_CURRENT >nul 2>nul
echo [OK] 已设置 只对插电状态生效 用电池时仍会正常休眠

echo.
echo ==================================================
echo   完成
echo     运行日志 logs\tvbox.log
echo     电视地址 output\status.md 顶部
echo     手动跑一次 双击 run-local.cmd
echo ==================================================
pause
