@echo off
echo ========================================
echo  Student Predictor - Chatbot Setup
echo ========================================
echo.

echo Installing Python dependencies...
cd backend
pip install google-generativeai
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Get your Gemini API key from: https://makersuite.google.com/app/apikey
echo 2. Set environment variable:
echo    $env:GEMINI_API_KEY="your_api_key_here"
echo 3. Start backend: python backend/main_simple.py
echo 4. Open web interface and look for chat icon
echo.
echo For detailed instructions, see GEMINI_SETUP.md
echo.
pause
