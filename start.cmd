@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  python start.py %*
) else (
  py -3 start.py %*
)
if errorlevel 1 (
  echo Check Python 3.12 and Node.js 24 installation.
  pause
  exit /b 1
)
