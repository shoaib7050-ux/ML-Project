# Deployment Guide
## Installation & Setup Instructions

---

## 📋 Prerequisites

### Required Software

**Development Tools:**
- Git 2.40+
- Node.js 18+ and npm 9+
- Python 3.12+
- pip 24+
- Code editor (VS Code recommended)

**Operating System:**
- Windows 10/11
- macOS 12+
- Linux (Ubuntu 20.04+)

---

## 🚀 Quick Start (5 Minutes)

### Step 1: Clone Repository

```bash
git clone https://github.com/your-repo/student-predictor.git
cd student-predictor
```

### Step 2: Start Backend

```bash
# Windows
.\start-backend.bat

# Linux/Mac
chmod +x start-backend.sh
./start-backend.sh
```

### Step 3: Start Frontend

```bash
# Windows
.\start-frontend.bat

# Linux/Mac
chmod +x start-frontend.sh
./start-frontend.sh
```

### Step 4: Access Application

Open browser: `http://localhost:8080`

---

## 🔧 Detailed Installation

### Backend Setup

**Step 1: Navigate to Backend**
```bash
cd 2-backend
```

**Step 2: Create Virtual Environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

**Step 3: Install Dependencies**
```bash
pip install -r requirements.txt
```

**Dependencies Installed:**
- fastapi==0.115.0
- uvicorn==0.32.1
- scikit-learn==1.7.2
- pandas==2.2.3
- numpy==1.26.2
- google-generativeai==0.8.5
- python-dotenv==1.0.0
- pydantic==2.5.0

**Step 4: Configure Environment**

Create `.env` file in `2-backend/`:
```env
# Google Gemini API
GEMINI_API_KEY=your_api_key_here

# Database
DATABASE_URL=sqlite:///./predictions.db

# CORS
CORS_ORIGINS=http://localhost:5173,http://localhost:8080

# Model Path
MODEL_PATH=./models
```

**Step 5: Train Model (First Time Only)**
```bash
cd ../3-model
python train.py
```

This will:
- Generate training data (1M samples)
- Train multiple models
- Select best model (Random Forest)
- Save model to `models/` directory

**Step 6: Copy Model to Backend**
```bash
# Windows
copy ..\3-model\models\*.pkl models\

# Linux/Mac
cp ../3-model/models/*.pkl models/
```

**Step 7: Start Backend Server**
```bash
cd ../2-backend
uvicorn main:app --reload --port 8000
```

**Verify Backend:**
- Open: `http://localhost:8000`
- Should see: `{"message": "Student Performance Predictor API"}`
- API Docs: `http://localhost:8000/docs`

---

### Frontend Setup

**Step 1: Navigate to Frontend**
```bash
cd 1-frontend
```

**Step 2: Install Dependencies**
```bash
npm install
```

**Dependencies Installed:**
- react@18.3.1
- react-dom@18.3.1
- react-router-dom@6.26.2
- typescript@5.5.3
- vite@5.4.19
- tailwindcss@3.4.1
- recharts@2.12.7
- @radix-ui/* (UI components)

**Step 3: Configure Environment**

Create `.env` file in `1-frontend/`:
```env
VITE_API_URL=http://localhost:8000
```

**Step 4: Start Development Server**
```bash
npm run dev
```

**Verify Frontend:**
- Open: `http://localhost:8080`
- Should see: Home page with navigation
- Check console for errors (F12)

---

## 🏗️ Production Deployment

### Backend Deployment (Heroku)

**Step 1: Prepare for Deployment**

Create `Procfile` in `2-backend/`:
```
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

Create `runtime.txt`:
```
python-3.12.0
```

**Step 2: Deploy to Heroku**
```bash
# Install Heroku CLI
# https://devcenter.heroku.com/articles/heroku-cli

# Login
heroku login

# Create app
heroku create student-predictor-api

# Set environment variables
heroku config:set GEMINI_API_KEY=your_key_here

# Deploy
git subtree push --prefix 2-backend heroku main

# Open
heroku open
```

---

### Frontend Deployment (Vercel)

**Step 1: Install Vercel CLI**
```bash
npm install -g vercel
```

**Step 2: Deploy**
```bash
cd 1-frontend
vercel

# Follow prompts:
# - Project name: student-predictor
# - Framework: Vite
# - Build command: npm run build
# - Output directory: dist
```

**Step 3: Configure Environment**
```bash
vercel env add VITE_API_URL production
# Enter: https://student-predictor-api.herokuapp.com
```

**Step 4: Deploy to Production**
```bash
vercel --prod
```

---

### Alternative: Docker Deployment

**Step 1: Create Dockerfile (Backend)**

`2-backend/Dockerfile`:
```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Step 2: Create Dockerfile (Frontend)**

`1-frontend/Dockerfile`:
```dockerfile
FROM node:18-alpine

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .

RUN npm run build

FROM nginx:alpine
COPY --from=0 /app/dist /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
```

**Step 3: Create docker-compose.yml**

```yaml
version: '3.8'

services:
  backend:
    build: ./2-backend
    ports:
      - "8000:8000"
    environment:
      - GEMINI_API_KEY=${GEMINI_API_KEY}
    volumes:
      - ./2-backend/models:/app/models

  frontend:
    build: ./1-frontend
    ports:
      - "80:80"
    depends_on:
      - backend
    environment:
      - VITE_API_URL=http://backend:8000
```

**Step 4: Deploy with Docker**
```bash
docker-compose up -d
```

---

## 🔐 Security Configuration

### Production Checklist

**Backend:**
- [ ] Change default secret keys
- [ ] Enable HTTPS
- [ ] Configure CORS properly
- [ ] Add rate limiting
- [ ] Enable authentication
- [ ] Set up logging
- [ ] Configure firewall
- [ ] Use environment variables

**Frontend:**
- [ ] Enable HTTPS
- [ ] Configure CSP headers
- [ ] Minify and bundle code
- [ ] Remove console.logs
- [ ] Add error boundaries
- [ ] Configure CDN
- [ ] Enable caching

**Database:**
- [ ] Use PostgreSQL in production
- [ ] Enable SSL connections
- [ ] Regular backups
- [ ] Access control
- [ ] Encryption at rest

---

## 📊 Monitoring & Logging

### Backend Logging

Add to `2-backend/main.py`:
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
```

### Error Tracking (Sentry)

```bash
pip install sentry-sdk
```

```python
import sentry_sdk

sentry_sdk.init(
    dsn="your-sentry-dsn",
    traces_sample_rate=1.0
)
```

### Performance Monitoring

```bash
pip install prometheus-fastapi-instrumentator
```

```python
from prometheus_fastapi_instrumentator import Instrumentator

Instrumentator().instrument(app).expose(app)
```

---

## 🧪 Testing Deployment

### Backend Tests

```bash
cd 2-backend
pytest tests/
```

### Frontend Tests

```bash
cd 1-frontend
npm run test
```

### Integration Tests

```bash
# Test API endpoints
curl http://localhost:8000/health

# Test prediction
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"weekly_self_study_hours":15,"attendance_percentage":85,"assignments_submitted":18,"class_participation":8.5,"total_score":78}'
```

---

## 🔄 Continuous Integration/Deployment

### GitHub Actions

Create `.github/workflows/ci.yml`:
```yaml
name: CI/CD

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.12'
    
    - name: Install dependencies
      run: |
        cd 2-backend
        pip install -r requirements.txt
    
    - name: Run tests
      run: |
        cd 2-backend
        pytest
    
    - name: Set up Node
      uses: actions/setup-node@v3
      with:
        node-version: '18'
    
    - name: Install frontend dependencies
      run: |
        cd 1-frontend
        npm install
    
    - name: Build frontend
      run: |
        cd 1-frontend
        npm run build
```

---

## 🐛 Troubleshooting Deployment

### Common Issues

**Issue 1: Port already in use**
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

**Issue 2: Module not found**
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

**Issue 3: CORS errors**
```python
# Update CORS origins in main.py
allow_origins=["http://localhost:8080", "https://yourdomain.com"]
```

**Issue 4: Model file not found**
```bash
# Retrain and copy model
cd 3-model
python train.py
copy models\*.pkl ..\2-backend\models\
```

---

## 📈 Performance Optimization

### Backend Optimization

1. **Enable Gzip Compression**
```python
from fastapi.middleware.gzip import GZipMiddleware
app.add_middleware(GZipMiddleware, minimum_size=1000)
```

2. **Add Caching**
```python
from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend
```

3. **Connection Pooling**
```python
from sqlalchemy.pool import QueuePool
engine = create_engine(DATABASE_URL, poolclass=QueuePool)
```

### Frontend Optimization

1. **Code Splitting**
```typescript
const Dashboard = lazy(() => import('./pages/Dashboard'));
```

2. **Image Optimization**
```bash
npm install vite-plugin-imagemin
```

3. **Bundle Analysis**
```bash
npm run build -- --analyze
```

---

## 📝 Maintenance

### Regular Tasks

**Daily:**
- Monitor error logs
- Check API response times
- Review user feedback

**Weekly:**
- Update dependencies
- Review security alerts
- Backup database
- Check disk space

**Monthly:**
- Retrain ML model with new data
- Performance audit
- Security audit
- Update documentation

---

## 🆘 Support

**Documentation:** `/5-docs/`  
**Issues:** GitHub Issues  
**Email:** support@studentpredictor.com  
**Team:** Shreya, Faizan, Iqra, Anjum

---

**Document Version**: 1.0  
**Last Updated**: November 20, 2025  
**Author**: Shreya, Faizan  
**Tested On**: Windows 11, Ubuntu 22.04, macOS 13
