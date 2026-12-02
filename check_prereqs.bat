@echo off
cd /d "%~dp0\.."
title Check Prerequisites
echo ============================================
echo   Checking prerequisites for Breach Checker
echo ============================================

python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Python is not installed or not in PATH.
    pause
    exit /b
) else (
    echo ✅ Python found.
)

npm -v >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Node.js / npm is not installed or not in PATH.
    pause
    exit /b
) else (
    echo ✅ npm found.
)

echo.
echo All prerequisites satisfied!
pause