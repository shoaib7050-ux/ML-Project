Write-Host "`n=== Testing Backend ===" -ForegroundColor Green
Write-Host ""

# Test 1: Check if backend is running
Write-Host "Test 1: Checking if backend is accessible..." -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "http://localhost:8000" -Method GET -TimeoutSec 5
    Write-Host "✓ Backend is running!" -ForegroundColor Green
    Write-Host "  Response: $($response.Content)" -ForegroundColor Gray
} catch {
    Write-Host "✗ Backend is NOT running!" -ForegroundColor Red
    Write-Host "  Error: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host ""
    Write-Host "Solution: Start the backend with:" -ForegroundColor Yellow
    Write-Host "  cd backend" -ForegroundColor Cyan
    Write-Host "  uvicorn main:app --reload --port 8000" -ForegroundColor Cyan
    Write-Host ""
    exit 1
}

Write-Host ""

# Test 2: Check health endpoint
Write-Host "Test 2: Checking health endpoint..." -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "http://localhost:8000/health" -Method GET -TimeoutSec 5
    $health = $response.Content | ConvertFrom-Json
    Write-Host "✓ Health check passed!" -ForegroundColor Green
    Write-Host "  Status: $($health.status)" -ForegroundColor Gray
    Write-Host "  Model loaded: $($health.model_loaded)" -ForegroundColor Gray
} catch {
    Write-Host "✗ Health check failed!" -ForegroundColor Red
    Write-Host "  Error: $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host ""

# Test 3: Test prediction endpoint
Write-Host "Test 3: Testing prediction endpoint..." -ForegroundColor Yellow
$testData = @{
    weekly_self_study_hours = 12.0
    attendance_percentage = 75.5
    class_participation = 7.0
    total_score = 70.0
} | ConvertTo-Json

try {
    $response = Invoke-RestMethod -Uri "http://localhost:8000/predict" -Method POST -Body $testData -ContentType "application/json" -TimeoutSec 10
    Write-Host "✓ Prediction successful!" -ForegroundColor Green
    Write-Host "  Prediction: $($response.prediction)" -ForegroundColor Gray
    Write-Host "  Probability: $($response.probability)" -ForegroundColor Gray
    Write-Host "  Confidence: $($response.confidence)" -ForegroundColor Gray
} catch {
    Write-Host "✗ Prediction failed!" -ForegroundColor Red
    Write-Host "  Error: $($_.Exception.Message)" -ForegroundColor Red
    
    if ($_.Exception.Message -like "*404*") {
        Write-Host ""
        Write-Host "Model not found! Train the model with:" -ForegroundColor Yellow
        Write-Host "  cd ml" -ForegroundColor Cyan
        Write-Host "  python train.py" -ForegroundColor Cyan
    }
}

Write-Host ""
Write-Host "=== Test Complete ===" -ForegroundColor Green
Write-Host ""
