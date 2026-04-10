@echo off
echo ========================================
echo  Automotive Assembly Digital Twin Demo
echo ========================================
echo.

echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

echo.
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Starting Digital Twin Dashboard...
echo Access the dashboard at: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

cd web_dashboard
python app.py

pause
