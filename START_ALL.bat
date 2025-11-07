@echo off
echo ========================================
echo Linker Complete System Startup
echo ========================================
echo.
echo Starting both Frontend and Backend...
echo.

REM Start Backend API in new window
echo [1/2] Starting Backend API...
start "Linker Backend API" cmd /k "cd backend && python workflow_api.py"
timeout /t 3 /nobreak >nul

REM Start Frontend in new window
echo [2/2] Starting Frontend...
start "Linker Frontend" cmd /k "cd frontend && npm start"

echo.
echo ========================================
echo System Starting!
echo ========================================
echo.
echo Backend API: http://localhost:8001
echo Frontend UI: http://localhost:3000
echo.
echo Two windows will open:
echo   1. Backend API Server
echo   2. Frontend Development Server
echo.
echo Wait ~30 seconds for frontend to compile...
echo Then open: http://localhost:3000
echo.
echo Press any key to exit this window...
pause >nul
