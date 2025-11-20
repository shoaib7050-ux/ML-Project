"""
Simplified FastAPI backend without SHAP dependency
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Dict, Any
import pickle
import json
import os
from datetime import datetime
import numpy as np

# Load environment variables from .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
    print("✓ Environment variables loaded from .env file")
except ImportError:
    print("⚠ python-dotenv not installed. Using system environment variables only.")
except Exception as e:
    print(f"⚠ Error loading .env file: {e}")

app = FastAPI(
    title="Student Performance Predictor API",
    description="ML-powered student performance prediction",
    version="1.0.0"
)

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

os.makedirs(MODEL_DIR, exist_ok=True)


# Pydantic models
class StudentFeatures(BaseModel):
    weekly_self_study_hours: float = Field(..., ge=0, le=40)
    attendance_percentage: float = Field(..., ge=0, le=100)
    assignments_submitted: int = Field(..., ge=0, le=20)
    class_participation: float = Field(..., ge=0, le=10)
    total_score: float = Field(..., ge=0, le=100)


class PredictionResponse(BaseModel):
    prediction: str
    probability: float
    confidence: float
    explanation: str
    shap_summary: List[Dict[str, Any]]
    timestamp: str


def load_model():
    """Load the active model from disk"""
    registry_path = os.path.join(MODEL_DIR, "model_registry.json")
    
    if not os.path.exists(registry_path):
        raise HTTPException(status_code=404, detail="No model registry found. Please train a model first.")
    
    with open(registry_path, 'r') as f:
        registry = json.load(f)
    
    if 'active_model' not in registry:
        raise HTTPException(status_code=404, detail="No active model found.")
    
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


def get_simple_explanation(features: StudentFeatures, prediction: str) -> List[Dict[str, Any]]:
    """Generate simple feature importance without SHAP"""
    feature_list = [
        {
            "feature": "attendance_percentage",
            "importance": features.attendance_percentage / 100.0,
            "value": features.attendance_percentage,
            "impact": "positive" if features.attendance_percentage > 70 else "negative"
        },
        {
            "feature": "total_score",
            "importance": features.total_score / 100.0,
            "value": features.total_score,
            "impact": "positive" if features.total_score > 60 else "negative"
        },
        {
            "feature": "assignments_submitted",
            "importance": features.assignments_submitted / 20.0,
            "value": features.assignments_submitted,
            "impact": "positive" if features.assignments_submitted > 12 else "negative"
        },
        {
            "feature": "weekly_self_study_hours",
            "importance": features.weekly_self_study_hours / 40.0,
            "value": features.weekly_self_study_hours,
            "impact": "positive" if features.weekly_self_study_hours > 10 else "negative"
        },
        {
            "feature": "class_participation",
            "importance": features.class_participation / 10.0,
            "value": features.class_participation,
            "impact": "positive" if features.class_participation > 5 else "negative"
        }
    ]
    
    # Sort by importance and return top 3
    feature_list.sort(key=lambda x: x['importance'], reverse=True)
    return feature_list[:3]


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
    try:
        registry_path = os.path.join(MODEL_DIR, "model_registry.json")
        model_loaded = os.path.exists(registry_path)
        return {
            "status": "healthy",
            "model_loaded": model_loaded,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        return {
            "status": "healthy",
            "model_loaded": False,
            "timestamp": datetime.now().isoformat()
        }


@app.post("/predict", response_model=PredictionResponse)
async def predict(features: StudentFeatures):
    """Predict student performance"""
    try:
        model_data = load_model()
        model = model_data['model']
        
        # Convert features to array
        X = features_to_array(features)
        
        # Make prediction
        prediction = model.predict(X)[0]
        probabilities = model.predict_proba(X)[0]
        
        # Get probability for predicted class
        predicted_class_idx = list(model.classes_).index(prediction)
        probability = float(probabilities[predicted_class_idx])
        
        # Calculate confidence
        confidence = float(max(probabilities) - min(probabilities))
        
        # Get simple explanation
        shap_summary = get_simple_explanation(features, str(prediction))
        
        # Generate explanation text
        explanation = f"Predicted performance: {prediction}. "
        if shap_summary:
            top_feature = shap_summary[0]
            explanation += f"Key factor: {top_feature['feature'].replace('_', ' ')} ({top_feature['value']:.1f}) has a {top_feature['impact']} impact."
        
        response = PredictionResponse(
            prediction=str(prediction),
            probability=probability,
            confidence=confidence,
            explanation=explanation,
            shap_summary=shap_summary,
            timestamp=datetime.now().isoformat()
        )
        
        return response
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")


@app.get("/models")
async def get_models():
    """Get model information"""
    try:
        registry_path = os.path.join(MODEL_DIR, "model_registry.json")
        if not os.path.exists(registry_path):
            return []
        
        with open(registry_path, 'r') as f:
            registry = json.load(f)
        
        models_info = []
        for model_name, model_data in registry.get('models', {}).items():
            models_info.append({
                "name": model_name,
                "version": model_data.get('version', '1.0'),
                "accuracy": model_data.get('accuracy', 0.0),
                "precision": model_data.get('precision', 0.0),
                "recall": model_data.get('recall', 0.0),
                "f1_score": model_data.get('f1_score', 0.0),
                "trained_at": model_data.get('trained_at', 'unknown')
            })
        
        return models_info
    except Exception as e:
        return []


# Include chatbot router
print("\n" + "="*60)
print("CHATBOT INITIALIZATION")
print("="*60)
try:
    from chatbot import router as chatbot_router
    app.include_router(chatbot_router, prefix="/api", tags=["chatbot"])
    print("✓ Chatbot router included")
    print("✓ Chatbot enabled")
    print("="*60 + "\n")
except Exception as e:
    print(f"✗ Chatbot not available: {e}")
    print("="*60 + "\n")
    import traceback
    traceback.print_exc()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
