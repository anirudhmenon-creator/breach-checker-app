@echo off
cd /d "%~dp0"
title Breach Checker Launcher
echo ============================================
echo   Starting Breach Checker App
echo ============================================

echo Launching backend...
start cmd /k "cd backend && call venv\Scripts\activate.bat && uvicorn app.main:app --reload || pause"

echo Launching frontend...
start cmd /k "cd frontend && npm run dev || pause"

echo Opening browser...
start http://localhost:5173

echo ============================================
echo   App is running now!
echo ============================================
pause