@echo off
echo ========================================
echo Linker Workflow API - Starting Server
echo ========================================
echo.

REM Check if Python is installed
where python >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Python is not installed!
    echo Please download and install Python from https://python.org/
    pause
    exit /b 1
)

echo [OK] Python is installed
python --version
echo.

REM Check if required packages are installed
echo [INFO] Checking dependencies...
python -c "import fastapi" 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [INFO] Installing FastAPI...
    pip install fastapi uvicorn
)

python -c "import uvicorn" 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [INFO] Installing Uvicorn...
    pip install uvicorn
)

echo [OK] Dependencies ready
echo.

echo ========================================
echo Starting Workflow API Server...
echo ========================================
echo.
echo API will be available at:
echo   - http://localhost:8000
echo   - API Docs: http://localhost:8000/docs
echo.
echo Press Ctrl+C to stop the server
echo.

REM Start the API server
python workflow_api.py
