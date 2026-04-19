@echo off
title AuthentiMedia Launcher
color 0B

echo =======================================================
echo     Starting AuthentiMedia Deepfake Detection Platform
echo =======================================================
echo.

echo [1/3] Checking for Docker...
docker --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    color 0C
    echo ERROR: Docker is not installed or not running! 
    echo Please make sure Docker Desktop is open and running, then try again.
    pause
    exit /b
)

echo [2/3] Building and starting local containers...
echo This may take a few moments on the first run.
docker-compose up -d --build

echo.
echo [3/3] Waiting for services to initialize...
timeout /t 5 /nobreak >nul

echo.
echo =======================================================
echo   Dashboard is launching in your default browser...
echo   (If it doesn't open, navigate to http://localhost:5173)
echo =======================================================
start http://localhost:5173

echo.
echo Platform is now running in the background!
echo Keep this window open if you want to remember the shutdown command.
echo.
echo Type "docker-compose down" in your terminal when you want to stop the servers.
pause
