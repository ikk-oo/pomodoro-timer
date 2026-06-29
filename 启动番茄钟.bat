@echo off
chcp 65001 >nul
title 番茄钟

set "EDGE=C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not exist "%EDGE%" set "EDGE=C:\Program Files\Microsoft\Edge\Application\msedge.exe"

set "HTML=%~dp0番茄钟.html"

if not exist "%HTML%" (
    echo 找不到番茄钟.html文件！
    pause
    exit /b 1
)

start "" "%EDGE%" --app="file:///%HTML:\=/%" --window-size=940,750 --disable-extensions --disable-sync --no-first-run
exit
