@echo off
REM 名序每日剪紙 － 檢查未來 N 天缺口並預產（預設 7 天）
cd /d "%~dp0"

if exist ".venv\Scripts\python.exe" (
  set "PY=.venv\Scripts\python.exe"
) else (
  set "PY=python"
)

"%PY%" run_daily_auto.py %*
set ERR=%ERRORLEVEL%
exit /b %ERR%
