@echo off
echo ========================================
echo  Starting Student Predictor with AI
echo ========================================
echo.

echo Step 1: Installing required packages...
pip install python-dotenv google-generativeai --quiet
echo.

echo Step 2: Checking configuration...
python check_config.py
if errorlevel 1 (
    echo.
    echo ========================================
    echo  Configuration check FAILED!
    echo ========================================
    echo.
    echo Please fix the issues above and try again.
    pause
    exit /b 1
)

echo.
echo ========================================
echo  Configuration OK! Starting backend...
echo ========================================
echo.

python backend/main_simple.py

pause
