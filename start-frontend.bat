@echo off
echo Starting Student Performance Predictor Frontend...
echo.

cd 1-frontend

echo Installing dependencies (if needed)...
call npm install --silent

echo.
echo Starting frontend server on http://localhost:8080
echo Press Ctrl+C to stop
echo.

npm run dev

cd ..
