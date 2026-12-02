@echo off
cd /d "%~dp0\..\backend"
title Backend Installer
echo ============================================
echo   Setting up Python backend
echo ============================================

if not exist requirements.txt (
    echo ❌ requirements.txt not found!
    pause
    exit /b
)

if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

call venv\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt
deactivate

echo ✅ Backend setup complete!
pause