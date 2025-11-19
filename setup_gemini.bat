@echo off
echo ========================================
echo  Gemini API Setup
echo ========================================
echo.

echo Installing required packages...
pip install python-dotenv google-generativeai
echo.

echo ========================================
echo Testing Gemini API...
echo ========================================
echo.

python test_gemini.py

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo If tests passed, you can now:
echo 1. Start backend: python backend/main_simple.py
echo 2. Open web interface
echo 3. Go to "AI Assistant" page
echo 4. Start chatting!
echo.
pause
