@echo off
cd /d "%~dp0"
where node >nul 2>nul
if %errorlevel% equ 0 (
    node start.cjs
    pause
    exit /b
)
where py >nul 2>nul
if %errorlevel% equ 0 (
    py -3 start.py
    pause
    exit /b
)
where python >nul 2>nul
if %errorlevel% equ 0 (
    python start.py
    pause
    exit /b
)
echo Install Node.js or Python 3 to use shared storage across demo pages.
echo You can also open index.html directly for individual features.
start "" "index.html"
pause
