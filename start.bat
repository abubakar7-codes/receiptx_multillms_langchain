@echo off
echo Starting Venther Workpad WhatsApp Agent...
echo.

REM Check if virtual environment exists
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
)

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate

REM Install/upgrade dependencies
echo Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt

REM Start the application
echo.
echo Starting server on http://localhost:8000
echo Press Ctrl+C to stop
echo.
uvicorn app.main:app --reload --port 8000

pause
