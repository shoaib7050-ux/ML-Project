# Project Structure

## Directory Layout

```
insight-predict/
│
├── frontend/                    # React Frontend Application
│   ├── src/
│   │   ├── components/         # Reusable UI components
│   │   ├── pages/              # Page components
│   │   ├── contexts/           # React contexts
│   │   ├── hooks/              # Custom React hooks
│   │   ├── lib/                # Utility libraries
│   │   └── styles/             # CSS/styling files
│   ├── public/                 # Static assets
│   ├── index.html              # HTML entry point
│   ├── package.json            # Frontend dependencies
│   └── vite.config.ts          # Vite configuration
│
├── backend/                     # Python FastAPI Backend
│   ├── models/                 # Trained ML models
│   ├── venv/                   # Python virtual environment
│   ├── main.py                 # FastAPI application
│   ├── chatbot.py              # AI chatbot endpoints
│   ├── batch_prediction.py     # Batch processing
│   ├── database.py             # Database configuration
│   ├── requirements.txt        # Python dependencies
│   └── .env                    # Environment variables
│
├── model/                       # ML Model Training
│   ├── data/                   # Training datasets
│   │   └── student_performance.csv
│   ├── models/                 # Saved model files
│   ├── train.py                # Model training script
│   ├── train_model.py          # Alternative training script
│   ├── eval.py                 # Model evaluation
│   ├── prediction.py           # Prediction utilities
│   ├── data_generator.py       # Synthetic data generation
│   └── requirements.txt        # ML dependencies
│
├── dataset/                     # Datasets and Data Files
│   ├── sample_students.csv     # Sample student data
│   └── training_data/          # Training datasets
│
├── docs/                        # Documentation
│   ├── README.md               # Main documentation
│   ├── SETUP.md                # Setup instructions
│   ├── API.md                  # API documentation
│   ├── MODEL.md                # Model documentation
│   ├── PROJECT_STRUCTURE.md    # This file
│   └── LICENSE                 # License file
│
├── demo/                        # Demo Files
│   └── screenshots/            # Application screenshots
│
├── agile/                       # Agile/Project Management
│   ├── sprints/                # Sprint planning
│   ├── backlog.md              # Product backlog
│   └── retrospectives/         # Sprint retrospectives
│
├── .github/                     # GitHub Configuration
│   └── workflows/              # CI/CD workflows
│
├── start-backend.bat            # Start backend server
├── start-frontend.bat           # Start frontend server
├── setup_gemini.bat             # Setup Gemini API
├── .env.example                 # Environment variables template
└── README.md                    # Project overview
```

## Key Components

### Frontend (`/frontend`)
- **Technology**: React 18 + TypeScript + Vite
- **UI Framework**: TailwindCSS + shadcn/ui
- **State Management**: React Context API
- **Routing**: React Router v6
- **Charts**: Recharts
- **Port**: 8080

### Backend (`/backend`)
- **Framework**: FastAPI
- **ML Library**: scikit-learn 1.7.2
- **AI**: Google Generative AI (Gemini)
- **Database**: SQLite (for history)
- **Port**: 8000

### Model (`/model`)
- **Algorithms**: Random Forest, Gradient Boosting, XGBoost
- **Features**: 5 input features (study hours, attendance, assignments, participation, score)
- **Output**: Grade prediction (A, B, C, D, F)
- **Accuracy**: ~99.6%

## File Naming Conventions

- **Python**: snake_case (e.g., `train_model.py`)
- **TypeScript/React**: PascalCase for components (e.g., `Dashboard.tsx`)
- **TypeScript/React**: camelCase for utilities (e.g., `apiClient.ts`)
- **Config files**: kebab-case (e.g., `vite.config.ts`)

## Environment Variables

### Backend (`.env`)
```
GEMINI_API_KEY=your_api_key_here
DATABASE_URL=sqlite:///./predictions.db
MODEL_PATH=./models
CORS_ORIGINS=http://localhost:5173,http://localhost:8080
```

### Frontend
Environment variables are set in `vite.config.ts` and accessed via `import.meta.env`

## Build and Deployment

### Development
```bash
# Start backend
.\start-backend.bat

# Start frontend
.\start-frontend.bat
```

### Production Build
```bash
# Frontend
cd frontend
npm run build

# Backend
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000
```

## Testing

### Frontend Tests
```bash
cd frontend
npm run test
```

### Backend Tests
```bash
cd backend
pytest
```

## Version Control

- **Main Branch**: Production-ready code
- **Develop Branch**: Integration branch
- **Feature Branches**: `feature/feature-name`
- **Bugfix Branches**: `bugfix/bug-description`

## Dependencies Management

### Frontend
- `package.json` - npm dependencies
- Update: `npm update`

### Backend
- `requirements.txt` - pip dependencies
- Update: `pip install -r requirements.txt --upgrade`

### Model
- Separate `requirements.txt` in `/model` directory
- Includes ML-specific libraries

## Data Flow

1. **User Input** → Frontend (React)
2. **API Request** → Backend (FastAPI)
3. **Model Prediction** → ML Model (scikit-learn)
4. **AI Chat** → Gemini API
5. **Response** → Frontend Display

## Security Considerations

- API keys stored in `.env` (not committed)
- CORS configured for specific origins
- Input validation on both frontend and backend
- SQL injection prevention (using ORMs)
- XSS protection (React's built-in escaping)
