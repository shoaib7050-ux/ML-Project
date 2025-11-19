# Student Performance Predictor

A full-stack ML application that predicts student academic performance using machine learning models with explainable AI features.

## 🎯 Features

- **Performance Prediction**: Predict student grades based on attendance, study hours, assignments, and participation
- **Explainable AI**: SHAP-based explanations showing which factors most influence predictions
- **What-If Analysis**: Interactive simulation to explore how changing behaviors affects outcomes
- **Cohort Analytics**: Dashboard with aggregate statistics and trends
- **Model Management**: Train, compare, and deploy multiple ML models
- **Calibrated Predictions**: Confidence scores with probability calibration
- **Export Capabilities**: Download predictions and reports as CSV
- **Responsive UI**: Mobile-friendly interface built with React and Tailwind CSS

## 🛠️ Tech Stack

### Frontend
- React 18 + TypeScript
- Vite (build tool)
- Tailwind CSS + shadcn/ui
- Recharts (visualizations)
- React Router (navigation)
- React Query (API state management)

### Backend
- FastAPI (Python web framework)
- scikit-learn (ML models)
- SHAP (explainability)
- pandas & numpy (data processing)
- SQLite (database)
- Pydantic (validation)

### ML Models
- Logistic Regression
- Decision Tree
- Random Forest
- XGBoost (optional)

### DevOps
- GitHub Actions (CI/CD)
- pytest (backend tests)
- Jest + React Testing Library (frontend tests)

## 🚀 Quick Start

### Prerequisites
- Node.js 18+ and npm
- Python 3.9+

### Local Development

#### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Generate synthetic data and train models
cd ../ml
python data_generator.py
python train.py

# Start backend server
cd ../backend
uvicorn main:app --reload --port 8000
```

#### Frontend Setup
```bash
npm install
npm run dev
```

Visit http://localhost:5173

## 📁 Project Structure

```
student-performance-predictor/
├── frontend/                 # React application
│   ├── src/
│   │   ├── components/      # Reusable UI components
│   │   ├── pages/           # Page components
│   │   ├── hooks/           # Custom React hooks
│   │   ├── contexts/        # React contexts
│   │   └── lib/             # Utilities
│   └── tests/               # Frontend tests
├── backend/                 # FastAPI application
│   ├── main.py             # API endpoints
│   ├── models/             # Saved ML models
│   ├── database.py         # SQLite setup
│   └── tests/              # Backend tests
├── ml/                      # ML training scripts
│   ├── train.py            # Model training
│   ├── eval.py             # Model evaluation
│   ├── data_generator.py   # Synthetic data generation
│   └── requirements.txt    # ML dependencies
└── .github/workflows/       # CI/CD workflows
```

## 🎬 Quick Demo Flow
1. Open app → Input student data (attendance: 85%, study hours: 15/week)
2. Get prediction with confidence score and SHAP explanation
3. Navigate to What-If simulator → Adjust study hours slider
4. See real-time prediction updates
5. View Dashboard → Cohort analytics and trends
6. Export predictions as CSV

## 🧪 Running Tests

### Backend Tests
```bash
cd backend
pytest tests/ -v --cov
```

### Frontend Tests
```bash
npm test
```

### Linting
```bash
# Backend
cd backend
flake8 . --max-line-length=120
black . --check

# Frontend
npm run lint
```

## 📊 API Endpoints

- `POST /predict` - Get prediction for student features
- `POST /train` - Train models on new data
- `GET /models` - List available models and metrics
- `GET /history` - Retrieve prediction history
- `POST /simulate` - Run what-if scenarios
- `GET /health` - Health check endpoint

Full API documentation: http://localhost:8000/docs

## 🌐 Deployment

### Render (Backend)
```bash
# Create new Web Service
# Build Command: pip install -r backend/requirements.txt
# Start Command: cd backend && uvicorn main:app --host 0.0.0.0 --port $PORT
```

### Vercel (Frontend)
```bash
npm install -g vercel
vercel --prod
```

### Environment Variables
```env
# Backend
DATABASE_URL=sqlite:///./predictions.db
MODEL_PATH=./models
CORS_ORIGINS=http://localhost:5173,https://your-frontend.vercel.app

# Frontend
VITE_API_URL=http://localhost:8000
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Code Quality Standards
- Python: Follow PEP 8, use type hints, run black formatter
- TypeScript: Use ESLint + Prettier, maintain type safety
- Tests: Maintain >80% code coverage
- Documentation: Update docs for new features

## 📝 License

MIT License - see LICENSE file for details

## 👥 Team

- ML Engineer: Model development and evaluation
- Backend Developer: API and data pipeline
- Frontend Developer: UI/UX implementation
- DevOps: CI/CD and deployment

## 🙏 Acknowledgments

- scikit-learn for ML algorithms
- SHAP for explainability
- shadcn/ui for beautiful components
- FastAPI for excellent API framework
