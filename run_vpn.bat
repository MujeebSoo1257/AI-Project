@echo off
REM Flask VPN System Startup Script
REM This script starts the VPN server

echo.
echo ============================================================
echo         FLASK VPN SYSTEM - STARTUP SCRIPT
echo ============================================================
echo.

REM Check if Python virtual environment exists
if not exist ".venv" (
    echo Creating Python virtual environment...
    python -m venv .venv
    echo Virtual environment created!
)

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

REM Install requirements
echo Installing dependencies...
pip install -r requirements.txt -q

REM Start the VPN server
echo.
echo ============================================================
echo Starting Flask VPN Server...
echo ============================================================
echo.

python "vpn system.py"

pause
