@echo off
title Linker Workflows - Start System
color 0B

echo ========================================
echo   LINKER WORKFLOWS
echo   Complete System Startup
echo ========================================
echo.

echo [1/2] Starting Backend API...
echo.
start "Backend API" cmd /k "cd backend && python workflow_api.py"
timeout /t 3 /nobreak >nul

echo [2/2] Starting Frontend UI...
echo.
start "Frontend UI" cmd /k "cd frontend && npm start"

echo.
echo ========================================
echo   SYSTEM STARTED
echo ========================================
echo.
echo Backend API: http://localhost:8001
echo Frontend UI: http://localhost:3000
echo.
echo Both services are running in separate windows.
echo Close those windows to stop the services.
echo.
echo Press any key to exit this window...
pause >nul
