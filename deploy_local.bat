@echo off
setlocal
TITLE ISO 27001 System - Local Deployment

echo ====================================================
echo   ISO 27001 SYSTEM - LOCAL DEPLOYMENT
echo   Setup & Start Script
echo ====================================================

REM 1. Check Python
python --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Python is not installed or not in PATH.
    pause
    exit /b 1
)

REM 2. Create Virtual Environment (Optional but recommended)
IF NOT EXIST "venv" (
    echo [INFO] Creating virtual environment...
    python -m venv venv
)

REM 3. Activate Venv
echo [INFO] Activating environment...
call venv\Scripts\activate

REM 4. Install Dependencies
echo [INFO] Installing/Updating dependencies...
python -m pip install --upgrade pip
python -m pip install -r requirements_web.txt

REM 5. Initialize DB
echo [INFO] Verifying Database...
python inicializar_web.py

REM 6. Start Server
echo.
echo ====================================================
echo   STARTING APPLICATION...
echo   Open your browser at: http://localhost:5013
echo   (Press Ctrl+C to stop)
echo ====================================================
python run_production.py

pause
