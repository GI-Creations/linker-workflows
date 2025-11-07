@echo off
echo ========================================
echo   LINKER WORKFLOWS UI
echo   Starting Frontend...
echo ========================================
echo.

REM Check if node_modules exists
if not exist "node_modules\" (
    echo [INFO] Installing dependencies...
    call npm install
    echo.
)

echo [INFO] Starting development server...
echo [INFO] UI will open at http://localhost:3000
echo.
echo [IMPORTANT] Make sure backend is running on port 8001
echo            Run: python backend/workflow_api.py
echo.

call npm start
