@echo off
echo Starting Student Performance Predictor Backend...
echo.

cd 2-backend

echo Checking if virtual environment exists...
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
    echo.
)

echo Activating virtual environment...
call venv\Scripts\activate

echo Installing dependencies...
pip install -r requirements.txt --quiet

echo.
echo Starting backend server on http://localhost:8000
echo Press Ctrl+C to stop
echo.

uvicorn main:app --reload --port 8000

cd ..
