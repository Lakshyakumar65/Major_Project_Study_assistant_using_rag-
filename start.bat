@echo off
echo ====================================
echo   AI Study Assistant - Launcher
echo ====================================
echo.

echo Starting backend server...
start "Backend Server" cmd /k "cd backend && uvicorn main:app --reload"

timeout /t 3 /nobreak >nul

echo Starting frontend server...
start "Frontend Server" cmd /k "cd frontend && python -m http.server 8080"

timeout /t 2 /nobreak >nul

echo.
echo ====================================
echo Both servers are starting!
echo.
echo Backend API: http://localhost:8000
echo Frontend UI: http://localhost:8080
echo.
echo Opening browser in 5 seconds...
echo ====================================

timeout /t 5 /nobreak >nul
start http://localhost:8080

echo.
echo Press any key to stop the servers...
pause >nul

taskkill /FI "WindowTitle eq Backend Server*" /T /F
taskkill /FI "WindowTitle eq Frontend Server*" /T /F
