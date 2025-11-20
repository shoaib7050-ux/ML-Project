# API Documentation
## REST API Reference Guide

---

## 📡 Base URL

**Development:** `http://localhost:8000`  
**Production:** `https://api.studentpredictor.com` (planned)

---

## 🔑 Authentication

Currently, the API is open for development. Authentication will be added in Sprint 2.

**Planned Authentication:**
```http
Authorization: Bearer <JWT_TOKEN>
```

---

## 📋 Prediction Endpoints

### 1. Single Student Prediction

**Endpoint:** `POST /predict`

**Description:** Predict grade for a single student

**Request Body:**
```json
{
  "weekly_self_study_hours": 15.5,
  "attendance_percentage": 85.0,
  "assignments_submitted": 18,
  "class_participation": 8.5,
  "total_score": 78.0
}
```

**Response:** `200 OK`
```json
{
  "prediction": "B",
  "probability": 0.92,
  "confidence": 0.85,
  "explanation": "Predicted performance: B. The most influential factor is total_score (78.0), which has a positive impact.",
  "shap_summary": [
    {
      "feature": "total_score",
      "importance": 0.45,
      "value": 78.0,
      "impact": "positive"
    },
    {
      "feature": "attendance_percentage",
      "importance": 0.30,
      "value": 85.0,
      "impact": "positive"
    }
  ],
  "timestamp": "2025-11-20T10:30:00"
}
```

**Error Responses:**
- `422 Unprocessable Entity`: Invalid input data
- `500 Internal Server Error`: Model loading error

---

### 2. What-If Simulation

**Endpoint:** `POST /simulate`

**Description:** Simulate changes to student features

**Request Body:**
```json
{
  "base_features": {
    "weekly_self_study_hours": 10.0,
    "attendance_percentage": 70.0,
    "assignments_submitted": 12,
    "class_participation": 5.0,
    "total_score": 65.0
  },
  "delta_changes": {
    "attendance_percentage": 15.0,
    "weekly_self_study_hours": 5.0
  }
}
```

**Response:** Same as `/predict`

---

### 3. Batch Upload

**Endpoint:** `POST /batch/upload`

**Description:** Upload CSV file for batch prediction

**Request:** `multipart/form-data`
```
file: student_data.csv
```

**CSV Format:**
```csv
student_id,weekly_self_study_hours,attendance_percentage,assignments_submitted,class_participation,total_score
S001,15.5,85.0,18,8.5,78.0
S002,12.0,75.0,15,7.0,70.0
```

**Response:** `200 OK`
```json
{
  "status": "success",
  "batch_id": "20251120_103000",
  "total_students": 20,
  "kpis": {
    "total_students": 20,
    "grade_distribution": {
      "A": 2,
      "B": 8,
      "C": 7,
      "D": 2,
      "F": 1
    },
    "at_risk_count": 3,
    "average_confidence": 0.87
  },
  "at_risk_students": [
    {
      "student_id": "S020",
      "prediction": "F",
      "risk_level": "high",
      "probability": 0.78
    }
  ],
  "results_file": "batch_results_20251120_103000.csv"
}
```

---

## 🤖 Chatbot Endpoints

### 1. Chat with AI

**Endpoint:** `POST /api/chat`

**Description:** Send message to AI chatbot

**Request Body:**
```json
{
  "message": "How can I improve my grade?",
  "history": [
    {
      "role": "user",
      "content": "What factors affect my grade?"
    },
    {
      "role": "assistant",
      "content": "The main factors are..."
    }
  ],
  "context": {
    "prediction": "C",
    "features": {
      "attendance_percentage": 75.0
    }
  }
}
```

**Response:** `200 OK`
```json
{
  "response": "To improve your grade, focus on these areas: 1) Increase attendance to at least 85%, 2) Complete more assignments (aim for 18/20), 3) Participate more actively in class discussions.",
  "timestamp": "2025-11-20T10:35:00"
}
```

---

### 2. Chatbot Health Check

**Endpoint:** `GET /api/chat/health`

**Response:** `200 OK`
```json
{
  "available": true,
  "provider": "Google Gemini",
  "api_key_configured": true,
  "model": "gemini-2.5-flash"
}
```

---

### 3. Get Suggestions

**Endpoint:** `POST /api/chat/suggestions`

**Request Body:**
```json
{
  "weekly_self_study_hours": 10.0,
  "attendance_percentage": 70.0,
  "assignments_submitted": 12,
  "class_participation": 5.0,
  "total_score": 65.0
}
```

**Response:** `200 OK`
```json
{
  "suggestions": [
    "Improve attendance to at least 80%",
    "Increase study time to 12-15 hours per week",
    "Complete more assignments (aim for 15+)",
    "Participate more actively in class"
  ],
  "ai_powered": true
}
```

---

## 📊 System Endpoints

### 1. Root Endpoint

**Endpoint:** `GET /`

**Response:** `200 OK`
```json
{
  "message": "Student Performance Predictor API",
  "version": "1.0.0",
  "docs": "/docs"
}
```

---

### 2. Health Check

**Endpoint:** `GET /health`

**Response:** `200 OK`
```json
{
  "status": "healthy",
  "model_loaded": true,
  "timestamp": "2025-11-20T10:40:00"
}
```

---

### 3. List Models

**Endpoint:** `GET /models`

**Response:** `200 OK`
```json
[
  {
    "name": "student_grade_model.pkl",
    "version": "1.0",
    "accuracy": 0.996,
    "precision": 0.996,
    "recall": 0.996,
    "f1_score": 0.996,
    "trained_at": "2025-11-20T00:00:00"
  }
]
```

---

### 4. Prediction History

**Endpoint:** `GET /history?limit=50`

**Response:** `200 OK`
```json
[
  {
    "features": {
      "weekly_self_study_hours": 15.5,
      "attendance_percentage": 85.0,
      "assignments_submitted": 18,
      "class_participation": 8.5,
      "total_score": 78.0
    },
    "prediction": {
      "prediction": "B",
      "probability": 0.92,
      "confidence": 0.85
    },
    "timestamp": "2025-11-20T10:30:00"
  }
]
```

---

## ⚠️ Error Codes

| Code | Description | Example |
|------|-------------|---------|
| 200 | Success | Request completed successfully |
| 400 | Bad Request | Invalid CSV format |
| 404 | Not Found | Model file not found |
| 422 | Validation Error | Invalid input data |
| 500 | Server Error | Model prediction failed |
| 503 | Service Unavailable | API key not configured |

**Error Response Format:**
```json
{
  "detail": "Prediction error: only integers, slices (:), ellipsis (...), numpy.newaxis (None) and integer or boolean arrays are valid indices"
}
```

---

## 📝 Request Validation

### Field Constraints

| Field | Type | Min | Max | Required |
|-------|------|-----|-----|----------|
| weekly_self_study_hours | float | 0 | 40 | Yes |
| attendance_percentage | float | 0 | 100 | Yes |
| assignments_submitted | int | 0 | 20 | Yes |
| class_participation | float | 0 | 10 | Yes |
| total_score | float | 0 | 100 | Yes |

---

## 🔄 Rate Limiting (Planned)

**Limits:**
- 100 requests per minute per IP
- 1000 requests per hour per user
- 10 batch uploads per hour

**Headers:**
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1637420400
```

---

## 📚 Interactive API Documentation

FastAPI provides automatic interactive documentation:

- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

---

## 💡 Usage Examples

### Python
```python
import requests

# Single prediction
response = requests.post(
    'http://localhost:8000/predict',
    json={
        'weekly_self_study_hours': 15.5,
        'attendance_percentage': 85.0,
        'assignments_submitted': 18,
        'class_participation': 8.5,
        'total_score': 78.0
    }
)
print(response.json())
```

### JavaScript
```javascript
// Single prediction
const response = await fetch('http://localhost:8000/predict', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    weekly_self_study_hours: 15.5,
    attendance_percentage: 85.0,
    assignments_submitted: 18,
    class_participation: 8.5,
    total_score: 78.0
  })
});
const data = await response.json();
console.log(data);
```

### cURL
```bash
# Single prediction
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "weekly_self_study_hours": 15.5,
    "attendance_percentage": 85.0,
    "assignments_submitted": 18,
    "class_participation": 8.5,
    "total_score": 78.0
  }'
```

---

**Document Version**: 1.0  
**Last Updated**: November 20, 2025  
**Author**: Shreya, Faizan, Anjum  
**API Version**: v1.0.0
