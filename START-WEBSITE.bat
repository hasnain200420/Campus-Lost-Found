@echo off
title Campus Lost ^& Found Portal
cd /d "%~dp0"

set "VENV_PY=E:\Campus-Lost-Found-venv\Scripts\python.exe"
if not exist "%VENV_PY%" (
    echo ERROR: Python environment not found at E:\Campus-Lost-Found-venv
    echo Please make sure the E: drive is available.
    pause
    exit /b 1
)

"%VENV_PY%" start_website.py
if %errorlevel% equ 42 exit /b
echo.
echo The website has stopped.
pause
