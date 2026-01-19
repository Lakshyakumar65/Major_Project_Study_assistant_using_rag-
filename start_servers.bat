@echo off
REM Simple script to check and start the AI Study Assistant

echo.
echo ===============================================
echo   AI Study Assistant - Server Starter
echo ===============================================
echo.

echo [1/3] Checking Python installation...
py --version
if errorlevel 1 (
    echo ERROR: Python not found!
    pause
    exit /b 1
)

echo.
echo [2/3] Starting Backend Server...
echo Backend will run on: http://localhost:8000
echo.
start "AI Study Assistant - Backend" cmd /k "cd /d %~dp0backend && py -m uvicorn main:app --reload"

timeout /t 3 /nobreak >nul

echo [3/3] Starting Frontend Server...
echo Frontend will run on: http://localhost:8080
echo.
start "AI Study Assistant - Frontend" cmd /k "cd /d %~dp0frontend && py -m http.server 8080"

echo.
echo ===============================================
echo   Servers are starting!
echo ===============================================
echo.
echo Backend API:  http://localhost:8000
echo Frontend UI:  http://localhost:8080
echo.
echo Opening browser in 5 seconds...
timeout /t 5 /nobreak >nul

start http://localhost:8080

echo.
echo Both servers are running in separate windows.
echo Close those windows to stop the servers.
echo.
pause
