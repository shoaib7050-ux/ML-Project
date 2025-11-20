"""
FastAPI backend for Student Performance Predictor
"""
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, validator
from typing import List, Dict, Optional, Any
import pickle
import json
import os
from datetime import datetime
import numpy as np
import pandas as pd
try:
    import shap
    SHAP_AVAILABLE = True
except ImportError:
    SHAP_AVAILABLE = False
    print("Warning: SHAP not available. Feature importance will be simplified.")

from sklearn.calibration import CalibratedClassifierCV

# Import chatbot router
from chatbot import router as chatbot_router

app = FastAPI(
    title="Student Performance Predictor API",
    description="ML-powered student performance prediction with explainability",
    version="1.0.0"
)

# Include chatbot router
app.include_router(chatbot_router, prefix="/api", tags=["chatbot"])

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "http://localhost:8080", "http://localhost:5174"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Paths
MODEL_DIR = "models"
MODEL_REGISTRY_PATH = os.path.join(MODEL_DIR, "model_registry.json")
HISTORY_PATH = "prediction_history.json"

os.makedirs(MODEL_DIR, exist_ok=True)


# Pydantic models
class StudentFeatures(BaseModel):
    weekly_self_study_hours: float = Field(..., ge=0, le=40, description="Weekly self-study hours")
    attendance_percentage: float = Field(..., ge=0, le=100, description="Attendance percentage")
    assignments_submitted: int = Field(..., ge=0, le=20, description="Number of assignments submitted")
    class_participation: float = Field(..., ge=0, le=10, description="Class participation score")
    total_score: float = Field(..., ge=0, le=100, description="Total academic score")
    
    @validator('*', pre=True)
    def validate_numeric(cls, v):
        if v is None:
            raise ValueError("Field cannot be None")
        return float(v)


class PredictionResponse(BaseModel):
    prediction: str
    probability: float
    confidence: float
    explanation: str
    shap_summary: List[Dict[str, Any]]
    timestamp: str


class SimulateRequest(BaseModel):
    base_features: StudentFeatures
    delta_changes: Dict[str, float]


class TrainRequest(BaseModel):
    data_path: Optional[str] = "../ml/student_data.csv"


class ModelInfo(BaseModel):
    name: str
    version: str
    accuracy: float
    precision: float
    recall: float
    f1_score: float
    trained_at: str


# Helper functions
def load_model_registry() -> Dict:
    """Load model registry from JSON file"""
    if os.path.exists(MODEL_REGISTRY_PATH):
        with open(MODEL_REGISTRY_PATH, 'r') as f:
            return json.load(f)
    return {}


def save_model_registry(registry: Dict):
    """Save model registry to JSON file"""
    with open(MODEL_REGISTRY_PATH, 'w') as f:
        json.dump(registry, f, indent=2)


def get_active_model():
    """Load the active model from disk"""
    registry = load_model_registry()
    if not registry or 'active_model' not in registry:
        raise HTTPException(status_code=404, detail="No trained model found. Please train a model first.")
    
    model_path = os.path.join(MODEL_DIR, registry['active_model'])
    if not os.path.exists(model_path):
        raise HTTPException(status_code=404, detail=f"Model file not found: {model_path}")
    
    with open(model_path, 'rb') as f:
        model_data = pickle.load(f)
    
    return model_data


def features_to_array(features: StudentFeatures) -> np.ndarray:
    """Convert StudentFeatures to numpy array"""
    return np.array([[
        features.weekly_self_study_hours,
        features.attendance_percentage,
        features.assignments_submitted,
        features.class_participation,
        features.total_score
    ]])


def get_shap_explanation(model, X: np.ndarray, feature_names: List[str]) -> List[Dict[str, Any]]:
    """Generate SHAP explanations for predictions"""
    if not SHAP_AVAILABLE:
        # Fallback: Use feature values as importance
        feature_importance = []
        for i, name in enumerate(feature_names):
            value = float(X[0][i])
            # Simple heuristic: higher values = more important
            importance = value / 100.0  # Normalize
            impact = "positive" if value > 50 else "negative"
            feature_importance.append({
                "feature": name,
                "importance": importance,
                "value": value,
                "impact": impact
            })
        feature_importance.sort(key=lambda x: x['importance'], reverse=True)
        return feature_importance[:3]
    
    try:
        # Use TreeExplainer for tree-based models, LinearExplainer for linear models
        if hasattr(model, 'tree_'):
            explainer = shap.TreeExplainer(model)
        else:
            # For linear models or other types
            explainer = shap.LinearExplainer(model, X)
        
        shap_values = explainer.shap_values(X)
        
        # Handle multi-class output
        if isinstance(shap_values, list):
            shap_values = shap_values[1]  # Use positive class
        
        # Get feature importance
        feature_importance = []
        for i, name in enumerate(feature_names):
            feature_importance.append({
                "feature": name,
                "importance": float(abs(shap_values[0][i])),
                "value": float(X[0][i]),
                "impact": "positive" if shap_values[0][i] > 0 else "negative"
            })
        
        # Sort by importance and return top 3
        feature_importance.sort(key=lambda x: x['importance'], reverse=True)
        return feature_importance[:3]
    
    except Exception as e:
        # Fallback to simple feature importance
        return [
            {"feature": name, "importance": 0.0, "value": float(X[0][i]), "impact": "neutral"}
            for i, name in enumerate(feature_names[:3])
        ]


def generate_explanation(prediction: str, shap_summary: List[Dict]) -> str:
    """Generate human-readable explanation"""
    if not shap_summary:
        return f"Predicted performance: {prediction}"
    
    top_feature = shap_summary[0]
    explanation = f"Predicted performance: {prediction}. "
    explanation += f"The most influential factor is {top_feature['feature']} "
    explanation += f"({top_feature['value']:.1f}), which has a {top_feature['impact']} impact. "
    
    if len(shap_summary) > 1:
        second_feature = shap_summary[1]
        explanation += f"Also important: {second_feature['feature']} ({second_feature['value']:.1f})."
    
    return explanation


def save_prediction_history(features: StudentFeatures, response: PredictionResponse):
    """Save prediction to history"""
    history = []
    if os.path.exists(HISTORY_PATH):
        with open(HISTORY_PATH, 'r') as f:
            history = json.load(f)
    
    history.append({
        "features": features.dict(),
        "prediction": response.dict(),
        "timestamp": response.timestamp
    })
    
    # Keep only last 100 predictions
    history = history[-100:]
    
    with open(HISTORY_PATH, 'w') as f:
        json.dump(history, f, indent=2)


# API Endpoints
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Student Performance Predictor API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    registry = load_model_registry()
    return {
        "status": "healthy",
        "model_loaded": bool(registry.get('active_model')),
        "timestamp": datetime.now().isoformat()
    }


@app.post("/predict", response_model=PredictionResponse)
async def predict(features: StudentFeatures):
    """
    Predict student performance based on input features
    """
    try:
        model_data = get_active_model()
        model = model_data['model']
        feature_names = model_data.get('feature_names', [
            'weekly_self_study_hours', 'attendance_percentage', 
            'class_participation', 'total_score'
        ])
        
        # Convert features to array
        X = features_to_array(features)
        
        # Make prediction
        prediction = model.predict(X)[0]
        probabilities = model.predict_proba(X)[0]
        
        # Get probability for predicted class
        predicted_class_idx = list(model.classes_).index(prediction)
        probability = float(probabilities[predicted_class_idx])
        
        # Calculate confidence (distance from decision boundary)
        confidence = float(max(probabilities) - min(probabilities))
        
        # Get SHAP explanation
        shap_summary = get_shap_explanation(model, X, feature_names)
        
        # Generate explanation
        explanation = generate_explanation(prediction, shap_summary)
        
        # Create response
        response = PredictionResponse(
            prediction=str(prediction),
            probability=probability,
            confidence=confidence,
            explanation=explanation,
            shap_summary=shap_summary,
            timestamp=datetime.now().isoformat()
        )
        
        # Save to history
        save_prediction_history(features, response)
        
        return response
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")


@app.post("/simulate", response_model=PredictionResponse)
async def simulate(request: SimulateRequest):
    """
    Simulate what-if scenarios by applying delta changes to base features
    """
    try:
        # Apply delta changes
        features_dict = request.base_features.dict()
        for key, delta in request.delta_changes.items():
            if key in features_dict:
                features_dict[key] = max(0, features_dict[key] + delta)
        
        # Create new features object
        modified_features = StudentFeatures(**features_dict)
        
        # Get prediction
        return await predict(modified_features)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Simulation error: {str(e)}")


@app.get("/models", response_model=List[ModelInfo])
async def get_models():
    """
    Get information about available models
    """
    registry = load_model_registry()
    
    if not registry or 'models' not in registry:
        return []
    
    models_info = []
    for model_name, model_data in registry.get('models', {}).items():
        models_info.append(ModelInfo(
            name=model_name,
            version=model_data.get('version', '1.0'),
            accuracy=model_data.get('accuracy', 0.0),
            precision=model_data.get('precision', 0.0),
            recall=model_data.get('recall', 0.0),
            f1_score=model_data.get('f1_score', 0.0),
            trained_at=model_data.get('trained_at', 'unknown')
        ))
    
    return models_info


@app.get("/history")
async def get_history(limit: int = 50):
    """
    Get prediction history
    """
    if not os.path.exists(HISTORY_PATH):
        return []
    
    with open(HISTORY_PATH, 'r') as f:
        history = json.load(f)
    
    return history[-limit:]


@app.post("/train")
async def train_model(request: TrainRequest):
    """
    Train models on provided data
    Note: This endpoint triggers the training script
    """
    try:
        import subprocess
        
        # Run training script
        result = subprocess.run(
            ['python', '../ml/train.py'],
            capture_output=True,
            text=True,
            timeout=300
        )
        
        if result.returncode != 0:
            raise HTTPException(status_code=500, detail=f"Training failed: {result.stderr}")
        
        # Reload model registry
        registry = load_model_registry()
        
        return {
            "status": "success",
            "message": "Model training completed",
            "active_model": registry.get('active_model'),
            "output": result.stdout
        }
    
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=500, detail="Training timeout")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Training error: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


# Batch prediction endpoints
from fastapi import File, UploadFile
from io import StringIO
from batch_prediction import BatchPredictor, AtRiskDetector


@app.post("/batch/upload")
async def upload_batch(file: UploadFile = File(...)):
    """
    Upload CSV file for batch prediction
    """
    try:
        # Read CSV
        contents = await file.read()
        df = pd.read_csv(StringIO(contents.decode('utf-8')))
        
        # Get active model
        registry = load_model_registry()
        if not registry or 'active_model' not in registry:
            raise HTTPException(status_code=404, detail="No trained model found")
        
        model_path = os.path.join(MODEL_DIR, registry['active_model'])
        predictor = BatchPredictor(model_path)
        
        # Validate CSV
        is_valid, errors = predictor.validate_csv(df)
        if not is_valid:
            raise HTTPException(status_code=400, detail={"errors": errors})
        
        # Run predictions
        results = predictor.predict_batch(df)
        
        # Compute KPIs
        kpis = predictor.compute_kpis(results)
        
        # Get at-risk students
        at_risk_students = predictor.get_at_risk_students(results, limit=50)
        
        # Save results to file
        batch_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        results_path = f"batch_results_{batch_id}.csv"
        results.to_csv(results_path, index=False)
        
        return {
            "status": "success",
            "batch_id": batch_id,
            "total_students": len(results),
            "kpis": kpis,
            "at_risk_students": at_risk_students,
            "results_file": results_path,
            "preview": results.head(10).to_dict('records')
        }
    
    except pd.errors.EmptyDataError:
        raise HTTPException(status_code=400, detail="Empty CSV file")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Batch prediction error: {str(e)}")


@app.get("/batch/kpis")
async def get_batch_kpis(batch_id: Optional[str] = None):
    """
    Get KPIs for a batch or latest batch
    """
    try:
        # Find batch file
        if batch_id:
            results_path = f"batch_results_{batch_id}.csv"
        else:
            # Get latest batch
            import glob
            batch_files = glob.glob("batch_results_*.csv")
            if not batch_files:
                raise HTTPException(status_code=404, detail="No batch results found")
            results_path = max(batch_files, key=os.path.getctime)
        
        if not os.path.exists(results_path):
            raise HTTPException(status_code=404, detail="Batch results not found")
        
        # Load results
        results = pd.read_csv(results_path)
        
        # Get model
        registry = load_model_registry()
        model_path = os.path.join(MODEL_DIR, registry['active_model'])
        predictor = BatchPredictor(model_path)
        
        # Compute KPIs
        kpis = predictor.compute_kpis(results)
        
        return kpis
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving KPIs: {str(e)}")


@app.get("/batch/at-risk")
async def get_at_risk_list(
    batch_id: Optional[str] = None,
    risk_level: Optional[str] = None,
    limit: int = 50
):
    """
    Get list of at-risk students
    """
    try:
        # Find batch file
        if batch_id:
            results_path = f"batch_results_{batch_id}.csv"
        else:
            import glob
            batch_files = glob.glob("batch_results_*.csv")
            if not batch_files:
                raise HTTPException(status_code=404, detail="No batch results found")
            results_path = max(batch_files, key=os.path.getctime)
        
        if not os.path.exists(results_path):
            raise HTTPException(status_code=404, detail="Batch results not found")
        
        # Load results
        results = pd.read_csv(results_path)
        
        # Filter by risk level if specified
        if risk_level:
            results = results[results['risk_level'] == risk_level]
        
        # Get model
        registry = load_model_registry()
        model_path = os.path.join(MODEL_DIR, registry['active_model'])
        predictor = BatchPredictor(model_path)
        
        # Get at-risk students
        at_risk_students = predictor.get_at_risk_students(results, limit=limit)
        
        return {
            "total_at_risk": len(at_risk_students),
            "students": at_risk_students
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving at-risk students: {str(e)}")


@app.get("/batch/student/{student_id}")
async def get_student_detail(student_id: str, batch_id: Optional[str] = None):
    """
    Get detailed information for a specific student
    """
    try:
        # Find batch file
        if batch_id:
            results_path = f"batch_results_{batch_id}.csv"
        else:
            import glob
            batch_files = glob.glob("batch_results_*.csv")
            if not batch_files:
                raise HTTPException(status_code=404, detail="No batch results found")
            results_path = max(batch_files, key=os.path.getctime)
        
        if not os.path.exists(results_path):
            raise HTTPException(status_code=404, detail="Batch results not found")
        
        # Load results
        results = pd.read_csv(results_path)
        
        # Find student
        student_row = results[results['student_id'] == student_id]
        if student_row.empty:
            raise HTTPException(status_code=404, detail="Student not found")
        
        student = student_row.iloc[0].to_dict()
        
        # Convert numpy types to Python types
        for key, value in student.items():
            if isinstance(value, (np.integer, np.floating)):
                student[key] = float(value)
        
        return student
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving student: {str(e)}")


@app.post("/batch/export")
async def export_batch(
    batch_id: Optional[str] = None,
    format: str = "csv",
    filter_at_risk: bool = False
):
    """
    Export batch results
    """
    try:
        # Find batch file
        if batch_id:
            results_path = f"batch_results_{batch_id}.csv"
        else:
            import glob
            batch_files = glob.glob("batch_results_*.csv")
            if not batch_files:
                raise HTTPException(status_code=404, detail="No batch results found")
            results_path = max(batch_files, key=os.path.getctime)
        
        if not os.path.exists(results_path):
            raise HTTPException(status_code=404, detail="Batch results not found")
        
        # Load results
        results = pd.read_csv(results_path)
        
        # Filter if requested
        if filter_at_risk:
            results = results[results['is_at_risk'] == True]
        
        # Export
        if format == "csv":
            export_path = f"export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            results.to_csv(export_path, index=False)
        elif format == "json":
            export_path = f"export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            results.to_json(export_path, orient='records', indent=2)
        else:
            raise HTTPException(status_code=400, detail="Unsupported format")
        
        return {
            "status": "success",
            "export_path": export_path,
            "record_count": len(results)
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Export error: {str(e)}")
