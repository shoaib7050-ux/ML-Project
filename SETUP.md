# Student Performance Predictor - Setup Guide

## Quick Start (5 minutes)

### Prerequisites Check
```bash
node --version  # Should be 18+
python --version  # Should be 3.9+
```

### 1. Clone and Install

```bash
# Clone repository
git clone <repository-url>
cd student-performance-predictor

# Install frontend dependencies
npm install

# Install backend dependencies
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cd ..
```

### 2. Generate Data and Train Models

```bash
# Navigate to ML directory
cd ml

# Install ML dependencies
pip install -r requirements.txt

# Generate synthetic dataset (creates student_data.csv)
python data_generator.py

# Train models (creates best_model_*.pkl in backend/models/)
python train.py

# Optional: Evaluate models (creates visualizations)
python eval.py

cd ..
```

Expected output:
```
✓ Saved 1000 samples to student_data.csv
✓ Model saved to ../backend/models/best_model_20241115_103000.pkl
✓ Registry updated
```

### 3. Start Backend

```bash
cd backend
uvicorn main:app --reload --port 8000
```

Backend will be available at:
- API: http://localhost:8000
- Docs: http://localhost:8000/docs

### 4. Start Frontend

```bash
# In a new terminal, from project root
npm run dev
```

Frontend will be available at: http://localhost:5173

### 5. Test the Application

1. Open http://localhost:5173
2. Enter student data:
   - Attendance: 85%
   - Study Hours: 18
   - Internal Marks: 78
   - Assignments: 17
   - Participation: 7.5
3. Click "Predict Performance"
4. View prediction with explanation

---

## Troubleshooting

### Issue: "No trained model found"

**Solution:**
```bash
cd ml
python train.py
```

### Issue: "Port 8000 already in use"

**Solution:**
```bash
# Find and kill process
# On Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# On macOS/Linux:
lsof -ti:8000 | xargs kill -9
```

### Issue: "CORS error in browser"

**Solution:**
Update `backend/main.py` CORS origins:
```python
allow_origins=["http://localhost:5173", "http://localhost:3000"]
```

### Issue: "Module not found" errors

**Solution:**
```bash
# Backend
cd backend
pip install -r requirements.txt

# Frontend
npm install
```

### Issue: "Database locked" error

**Solution:**
```bash
# Delete and recreate database
cd backend
rm predictions.db
python -c "from database import init_database; init_database()"
```

---

## Development Workflow

### Running Tests

**Backend Tests:**
```bash
cd backend
pytest tests/ -v --cov
```

**Frontend Tests:**
```bash
npm test
```

**Run All Tests:**
```bash
# Backend
cd backend && pytest tests/ -v && cd ..

# Frontend
npm test -- --run
```

### Code Formatting

**Backend (Python):**
```bash
cd backend
black .
flake8 .
```

**Frontend (TypeScript):**
```bash
npm run format
npm run lint
```

### Adding New Features

1. **Create feature branch:**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make changes and test:**
   ```bash
   # Run tests
   npm test
   cd backend && pytest tests/
   ```

3. **Commit and push:**
   ```bash
   git add .
   git commit -m "Add: your feature description"
   git push origin feature/your-feature-name
   ```

4. **Create Pull Request**

---

## Environment Configuration

### Backend (.env)

Create `backend/.env`:
```env
DATABASE_URL=sqlite:///./predictions.db
MODEL_PATH=./models
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
```

### Frontend (.env)

Create `.env`:
```env
VITE_API_URL=http://localhost:8000
```

---

## Project Structure

```
student-performance-predictor/
├── backend/                 # FastAPI backend
│   ├── main.py             # API endpoints
│   ├── database.py         # Database setup
│   ├── models/             # Saved ML models
│   ├── tests/              # Backend tests
│   └── requirements.txt    # Python dependencies
├── ml/                      # ML training scripts
│   ├── train.py            # Model training
│   ├── eval.py             # Model evaluation
│   ├── data_generator.py   # Data generation
│   └── requirements.txt    # ML dependencies
├── src/                     # React frontend
│   ├── components/         # UI components
│   ├── pages/              # Page components
│   ├── lib/                # Utilities & API client
│   └── test/               # Frontend tests
├── .github/workflows/       # CI/CD pipelines
└── README.md               # Main documentation
```

---

## Next Steps

1. **Explore the Demo:**
   - Try the 8 demo samples in `ml/demo_samples.json`
   - Test what-if scenarios in `/simulate`
   - View analytics in `/dashboard`

2. **Customize the Model:**
   - Modify features in `ml/data_generator.py`
   - Adjust hyperparameters in `ml/train.py`
   - Retrain and compare models

3. **Extend the API:**
   - Add new endpoints in `backend/main.py`
   - Implement batch predictions
   - Add authentication

4. **Enhance the UI:**
   - Add new visualizations
   - Implement dark mode
   - Create mobile-responsive layouts

5. **Deploy to Production:**
   - Follow `docs/deployment.md`
   - Set up monitoring
   - Configure CI/CD

---

## Getting Help

- **Documentation:** See `docs/` directory
- **API Docs:** http://localhost:8000/docs
- **Issues:** Create GitHub issue
- **Demo:** Follow `docs/demo_script.md`

---

## Useful Commands

```bash
# Start development
npm run dev                    # Frontend
cd backend && uvicorn main:app --reload  # Backend

# Run tests
npm test                       # Frontend tests
cd backend && pytest tests/    # Backend tests

# Format code
npm run format                 # Frontend
cd backend && black .          # Backend

# Build for production
npm run build                  # Frontend

# View logs
cd backend && tail -f app.log  # Backend logs
```

---

## Performance Benchmarks

**Expected Performance:**
- API Response Time: <100ms (p95)
- Frontend Load Time: <2s (First Contentful Paint)
- Model Inference: <50ms
- Database Query: <10ms

**System Requirements:**
- CPU: 2+ cores
- RAM: 4GB minimum, 8GB recommended
- Disk: 2GB free space
- Network: 10 Mbps

---

## Security Notes

- Change default CORS origins in production
- Use environment variables for sensitive data
- Enable HTTPS in production
- Implement rate limiting for API
- Regular security updates

---

## License

MIT License - See LICENSE file for details
