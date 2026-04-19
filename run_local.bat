@echo off
title AuthentiMedia Local Dev Server
color 0A

echo =======================================================
echo     Starting AuthentiMedia (Local Desktop Mode)
echo =======================================================
echo.

echo [1/3] Setting up Python dependencies...
cd backend
python -m venv venv
call venv\Scripts\activate.bat
pip install -r requirements.txt >nul 2>&1
echo Done.

echo.
echo [2/3] Starting Backend Server...
start "FastAPI Backend" cmd /c "call venv\Scripts\activate.bat && uvicorn app.main:app --host 127.0.0.1 --port 8000"

cd ..\frontend

echo.
echo [3/3] Setting up Node dependencies and Frontend Server...
call npm install >nul 2>&1
start "React Frontend" cmd /c "npm run dev"

echo.
echo Waiting for services to boot up...
timeout /t 5 /nobreak >nul

echo.
echo =======================================================
echo   Dashboard is launching in your default browser...
echo   (If it doesn't open, navigate to http://localhost:5173)
echo =======================================================
start http://localhost:5173

echo.
echo Everything is running! You should see two black command windows 
echo running in the background for the API and Frontend. 
echo Close them when you want to stop the application.
pause
