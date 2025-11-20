# Technical Architecture & Design
## System Design Document

---

## 🏗️ Architecture Overview

### System Components

The Student Performance Predictor follows a **three-tier architecture**:

1. **Presentation Layer** (Frontend)
2. **Application Layer** (Backend API)
3. **Data Layer** (ML Models + Database)

---

## 🎨 Frontend Architecture

### Technology Stack
- **Framework**: React 18.3 with TypeScript
- **Build Tool**: Vite 5.4 (Fast HMR, optimized builds)
- **Styling**: TailwindCSS 3.4 + shadcn/ui components
- **State Management**: React Context API
- **Routing**: React Router v6
- **Charts**: Recharts 2.12
- **HTTP Client**: Fetch API with custom wrapper

### Directory Structure
```
1-frontend/
├── src/
│   ├── components/        # Reusable UI components
│   │   ├── ui/           # shadcn/ui components
│   │   ├── Navbar.tsx
│   │   └── Footer.tsx
│   ├── pages/            # Route components
│   │   ├── Home.tsx
│   │   ├── Dashboard.tsx
│   │   ├── Predictor.tsx
│   │   ├── Chatbot.tsx
│   │   └── History.tsx
│   ├── contexts/         # React contexts
│   │   └── AuthContext.tsx
│   ├── hooks/            # Custom hooks
│   │   └── useApi.ts
│   ├── lib/              # Utilities
│   │   ├── api.ts
│   │   └── utils.ts
│   ├── styles/           # Global styles
│   ├── App.tsx           # Root component
│   └── main.tsx          # Entry point
├── public/               # Static assets
├── index.html
├── vite.config.ts
└── package.json
```

### Component Architecture

```
App
├── Navbar
├── Router
│   ├── Home
│   ├── Dashboard
│   │   ├── StatsCards
│   │   ├── GradeChart
│   │   ├── RiskChart
│   │   └── TrendsChart
│   ├── Predictor
│   │   ├── FileUpload
│   │   ├── GoogleSheetsImport
│   │   └── ResultsTable
│   ├── Chatbot
│   │   ├── ChatWindow
│   │   ├── MessageList
│   │   └── InputBox
│   └── History
│       └── PredictionHistory
└── Footer
```

### State Management

**Context Providers:**
- `AuthContext`: User authentication state
- `ThemeContext`: Dark/light mode
- `NotificationContext`: Toast notifications

**Local State:**
- Component-level state with `useState`
- Form state with `react-hook-form`
- API data caching with custom hooks

### API Integration

```typescript
// lib/api.ts
class APIClient {
  private baseURL = 'http://localhost:8000';
  
  async predict(features: StudentFeatures) {
    return this.post('/predict', features);
  }
  
  async batchPredict(file: File) {
    const formData = new FormData();
    formData.append('file', file);
    return this.post('/batch/upload', formData);
  }
  
  async chat(message: string, history: ChatMessage[]) {
    return this.post('/api/chat', { message, history });
  }
}
```

---

## ⚙️ Backend Architecture

### Technology Stack
- **Framework**: FastAPI 0.115
- **Server**: Uvicorn (ASGI)
- **ML Library**: scikit-learn 1.7.2
- **AI**: Google Generative AI (Gemini 2.5 Flash)
- **Database**: SQLite (development), PostgreSQL (production)
- **Validation**: Pydantic v2

### Directory Structure
```
2-backend/
├── models/               # Trained ML models
│   ├── student_grade_model.pkl
│   └── model_registry.json
├── venv/                 # Python virtual environment
├── main.py               # FastAPI application
├── chatbot.py            # AI chatbot endpoints
├── batch_prediction.py   # Batch processing
├── database.py           # Database models
├── .env                  # Environment variables
└── requirements.txt      # Python dependencies
```

### API Endpoints

**Prediction Endpoints:**
```python
POST   /predict              # Single prediction
POST   /simulate             # What-if scenarios
POST   /batch/upload         # CSV batch upload
GET    /batch/kpis           # Batch KPIs
GET    /batch/at-risk        # At-risk students
GET    /batch/student/{id}   # Student details
```

**Chatbot Endpoints:**
```python
POST   /api/chat             # Chat with AI
GET    /api/chat/health      # Chatbot status
POST   /api/chat/suggestions # Get suggestions
```

**System Endpoints:**
```python
GET    /                     # Root endpoint
GET    /health               # Health check
GET    /models               # List models
GET    /history              # Prediction history
POST   /train                # Train new model
```

### Request/Response Models

```python
# Pydantic models
class StudentFeatures(BaseModel):
    weekly_self_study_hours: float = Field(ge=0, le=40)
    attendance_percentage: float = Field(ge=0, le=100)
    assignments_submitted: int = Field(ge=0, le=20)
    class_participation: float = Field(ge=0, le=10)
    total_score: float = Field(ge=0, le=100)

class PredictionResponse(BaseModel):
    prediction: str
    probability: float
    confidence: float
    explanation: str
    shap_summary: List[Dict[str, Any]]
    timestamp: str
```

### Middleware & Security

**CORS Configuration:**
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:8080"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**Error Handling:**
- Custom exception handlers
- Validation errors (422)
- Not found errors (404)
- Server errors (500)
- Detailed error messages

---

## 🤖 Machine Learning Architecture

### Model Pipeline

```
Data Input
    ↓
Data Validation
    ↓
Feature Engineering
    ↓
Model Loading
    ↓
Prediction
    ↓
Post-processing
    ↓
Response
```

### Model Training Process

```python
# 3-model/train.py
1. Load CSV data (1M samples)
2. Drop student_id column
3. Encode target labels (A, B, C, D, F)
4. Split train/test (80/20)
5. Train multiple models:
   - Random Forest
   - Gradient Boosting
   - XGBoost
6. Select best model (highest accuracy)
7. Save model + metadata
```

### Model Storage Format

```python
model_data = {
    'model': trained_model,           # sklearn model
    'label_encoder': encoder,         # Label encoder
    'feature_names': [                # Feature list
        'weekly_self_study_hours',
        'attendance_percentage',
        'assignments_submitted',
        'class_participation',
        'total_score'
    ]
}
```

### Prediction Flow

```python
def predict(features: StudentFeatures):
    # 1. Load model
    model_data = get_active_model()
    model = model_data['model']
    
    # 2. Convert to array
    X = features_to_array(features)
    
    # 3. Predict
    prediction = model.predict(X)[0]
    probabilities = model.predict_proba(X)[0]
    
    # 4. Calculate confidence
    confidence = max(probabilities) - min(probabilities)
    
    # 5. Generate explanation
    explanation = generate_explanation(prediction)
    
    return PredictionResponse(...)
```

---

## 🗄️ Database Design

### Schema

**predictions table:**
```sql
CREATE TABLE predictions (
    id INTEGER PRIMARY KEY,
    student_id VARCHAR(50),
    features JSON,
    prediction VARCHAR(1),
    probability FLOAT,
    confidence FLOAT,
    timestamp DATETIME,
    user_id INTEGER
);
```

**chat_history table:**
```sql
CREATE TABLE chat_history (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    message TEXT,
    response TEXT,
    context JSON,
    timestamp DATETIME
);
```

---

## 🔄 Data Flow

### Single Prediction Flow

```
User Input (Frontend)
    ↓
Validation (Frontend)
    ↓
HTTP POST /predict
    ↓
Request Validation (Backend)
    ↓
Load ML Model
    ↓
Feature Transformation
    ↓
Model Prediction
    ↓
Generate Explanation
    ↓
Save to History
    ↓
JSON Response
    ↓
Display Results (Frontend)
```

### Batch Prediction Flow

```
CSV File Upload
    ↓
File Validation
    ↓
Parse CSV
    ↓
Validate Columns
    ↓
Process Each Row
    ↓
Batch Prediction
    ↓
Calculate KPIs
    ↓
Identify At-Risk
    ↓
Save Results
    ↓
Return Summary
```

---

## 🔐 Security Architecture

### Authentication (Planned)
- JWT tokens
- Refresh tokens
- Password hashing (bcrypt)
- Session management

### Authorization
- Role-based access control (RBAC)
- Admin, Teacher, Student roles
- Permission-based endpoints

### Data Security
- Input validation (Pydantic)
- SQL injection prevention
- XSS protection (React escaping)
- HTTPS in production
- Environment variables for secrets

---

## 📊 Performance Optimization

### Frontend
- Code splitting (React.lazy)
- Image optimization
- Lazy loading
- Memoization (useMemo, useCallback)
- Virtual scrolling for large lists

### Backend
- Async/await for I/O operations
- Connection pooling
- Response caching
- Batch processing optimization
- Model loading on startup

### Database
- Indexed columns
- Query optimization
- Connection pooling
- Prepared statements

---

## 🧪 Testing Strategy

### Frontend Testing
- Unit tests (Vitest)
- Component tests (React Testing Library)
- E2E tests (Playwright)
- Visual regression tests

### Backend Testing
- Unit tests (pytest)
- Integration tests
- API tests (Postman/pytest)
- Load testing (Locust)

### ML Testing
- Model accuracy tests
- Prediction consistency tests
- Edge case handling
- Performance benchmarks

---

## 📈 Monitoring & Logging

### Application Monitoring
- Error tracking (Sentry)
- Performance monitoring
- API response times
- User analytics

### Logging
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)
logger.info("Prediction request received")
```

---

## 🚀 Deployment Architecture

### Development
```
Frontend: http://localhost:8080 (Vite dev server)
Backend:  http://localhost:8000 (Uvicorn)
Database: SQLite (local file)
```

### Production (Planned)
```
Frontend: Vercel/Netlify (CDN)
Backend:  AWS EC2/Heroku (Docker)
Database: PostgreSQL (AWS RDS)
Storage:  AWS S3 (model files)
```

---

**Document Version**: 1.0  
**Last Updated**: November 20, 2025  
**Author**: Shreya, Faizan  
**Reviewed By**: Team
