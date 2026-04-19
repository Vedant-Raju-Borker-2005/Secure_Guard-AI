@echo off
title SecureGuardAI - One Click Run
color 0B

echo =======================================================
echo     Starting SecureGuardAI Platform
echo =======================================================
echo.

echo [1/3] Setting up Python Backend...
cd /d "%~dp0backend"
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)
call venv\Scripts\activate.bat
echo Installing backend dependencies...
pip install -r requirements.txt -q

echo.
echo [2/3] Starting FastAPI Backend Server...
:: Setting PYTHONPATH ensures background tasks can correctly resolve imports like `video_pipeline`
start "SecureGuardAI Backend" cmd /c "call venv\Scripts\activate.bat && set PYTHONPATH=%%cd%% && uvicorn app.main:app --host 127.0.0.1 --port 8000"

echo.
echo [3/3] Setting up Frontend ^& Launching...
cd /d "%~dp0frontend"
if not exist "node_modules" (
    echo Installing node modules...
    call npm install
)

:: Since we updated vite.config.ts with `open: true`, this will automatically open the browser when ready.
start "SecureGuardAI Frontend" cmd /c "npm run dev"

echo.
echo =======================================================
echo   Platform is booting up!
echo   Your browser will open automatically at http://localhost:5173
echo   once the frontend server is ready.
echo =======================================================
echo.
echo Close the two newly opened popup terminal windows to stop the servers.
pause
