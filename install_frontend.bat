@echo off
cd /d "%~dp0\..\frontend"
title Frontend Installer
echo ============================================
echo   Setting up React frontend
echo ============================================

if not exist package.json (
    echo ❌ package.json not found!
    pause
    exit /b
)

if not exist node_modules (
    echo Installing Node.js dependencies...
    npm install
)

echo ✅ Frontend setup complete!
pause