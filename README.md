# Student Performance Predictor

AI-powered student performance prediction system with ML models and interactive dashboard.

## Project Structure

```
├── 1-frontend/        # React + TypeScript frontend
├── 2-backend/         # Python FastAPI backend
├── 3-model/           # ML model training scripts
├── 4-dataset/         # Training datasets
├── 5-docs/            # Documentation
├── 6-demo/            # Demo files and examples
└── 7-agile/           # Project management docs
```

## Quick Start

### Prerequisites
- Python 3.12+
- Node.js 18+
- pip and npm

### Installation

1. **Backend Setup**
```bash
cd 2-backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

2. **Frontend Setup**
```bash
cd 1-frontend
npm install
```

3. **Train Model**
```bash
cd 3-model
python train.py
```

### Running the Application

**Start Backend:**
```bash
.\start-backend.bat
```

**Start Frontend:**
```bash
.\start-frontend.bat
```

Access the application at: http://localhost:8080

## Features

- 📊 Student performance prediction using ML
- 🤖 AI-powered chatbot (Google Gemini)
- 📈 Interactive analytics dashboard
- 📁 CSV and Google Sheets import
- 🎯 Risk assessment and intervention strategies
- 📉 Performance visualization

## Tech Stack

**Frontend:**
- React 18
- TypeScript
- TailwindCSS
- Recharts
- React Router

**Backend:**
- FastAPI
- Python 3.12
- scikit-learn
- Google Generative AI

**ML Models:**
- Random Forest Classifier
- Gradient Boosting
- XGBoost

## Documentation

See `/docs` folder for detailed documentation:
- [Setup Guide](docs/SETUP.md)
- [API Documentation](docs/API.md)
- [Model Training](docs/MODEL.md)

## License

See [LICENSE](docs/LICENSE) file for details.
