@echo off
echo Starting Student Performance Predictor Frontend...
echo.

echo Installing dependencies (if needed)...
call npm install --silent

echo.
echo Starting frontend server on http://localhost:5173
echo Press Ctrl+C to stop
echo.

npm run dev
