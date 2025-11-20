"""
Unit tests for FastAPI endpoints
"""
import pytest
from fastapi.testclient import TestClient
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import app

client = TestClient(app)


class TestHealthEndpoint:
    """Tests for health check endpoint"""
    
    def test_health_check(self):
        """Test health endpoint returns 200"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert data["status"] == "healthy"
        assert "model_loaded" in data
        assert "timestamp" in data


class TestRootEndpoint:
    """Tests for root endpoint"""
    
    def test_root(self):
        """Test root endpoint returns API info"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data
        assert data["version"] == "1.0.0"


class TestPredictEndpoint:
    """Tests for prediction endpoint"""
    
    def test_predict_valid_input(self):
        """Test prediction with valid student features"""
        payload = {
            "weekly_self_study_hours": 12.0,
            "attendance_percentage": 75.5,
            "class_participation": 7.0,
            "total_score": 70.0
        }
        
        response = client.post("/predict", json=payload)
        
        # May fail if no model is trained yet
        if response.status_code == 404:
            pytest.skip("No trained model available")
        
        assert response.status_code == 200
        data = response.json()
        
        # Check response structure
        assert "prediction" in data
        assert "probability" in data
        assert "confidence" in data
        assert "explanation" in data
        assert "shap_summary" in data
        assert "timestamp" in data
        
        # Check data types
        assert isinstance(data["prediction"], str)
        assert isinstance(data["probability"], float)
        assert isinstance(data["confidence"], float)
        assert isinstance(data["explanation"], str)
        assert isinstance(data["shap_summary"], list)
        
        # Check value ranges
        assert 0 <= data["probability"] <= 1
        assert 0 <= data["confidence"] <= 1
    
    def test_predict_invalid_attendance(self):
        """Test prediction with invalid attendance value"""
        payload = {
            "attendance_percentage": 150.0,  # Invalid: > 100
            "weekly_self_study_hours": 12.0,
            "class_participation": 7.0,
            "total_score": 70.0
        }
        
        response = client.post("/predict", json=payload)
        assert response.status_code == 422  # Validation error
    
    def test_predict_invalid_study_hours(self):
        """Test prediction with invalid study hours"""
        payload = {
            "attendance_percentage": 75.5,
            "weekly_self_study_hours": 50.0,  # Invalid: > 40
            "class_participation": 7.0,
            "total_score": 70.0
        }
        
        response = client.post("/predict", json=payload)
        assert response.status_code == 422
    
    def test_predict_missing_field(self):
        """Test prediction with missing required field"""
        payload = {
            "attendance_percentage": 75.5,
            "weekly_self_study_hours": 12.0,
            # Missing total_score
            "class_participation": 7.0
        }
        
        response = client.post("/predict", json=payload)
        assert response.status_code == 422
    
    def test_predict_negative_values(self):
        """Test prediction with negative values"""
        payload = {
            "attendance_percentage": -10.0,  # Invalid: negative
            "weekly_self_study_hours": 12.0,
            "class_participation": 7.0,
            "total_score": 70.0
        }
        
        response = client.post("/predict", json=payload)
        assert response.status_code == 422


class TestSimulateEndpoint:
    """Tests for simulation endpoint"""
    
    def test_simulate_valid_input(self):
        """Test simulation with valid delta changes"""
        payload = {
            "base_features": {
                "weekly_self_study_hours": 12.0,
                "attendance_percentage": 75.5,
                "class_participation": 7.0,
                "total_score": 70.0
            },
            "delta_changes": {
                "weekly_self_study_hours": 5.0,  # Increase by 5 hours
                "attendance_percentage": -10.0  # Decrease by 10%
            }
        }
        
        response = client.post("/simulate", json=payload)
        
        if response.status_code == 404:
            pytest.skip("No trained model available")
        
        assert response.status_code == 200
        data = response.json()
        
        # Check response structure (same as predict)
        assert "prediction" in data
        assert "probability" in data
        assert "confidence" in data


class TestModelsEndpoint:
    """Tests for models endpoint"""
    
    def test_get_models(self):
        """Test retrieving model information"""
        response = client.get("/models")
        assert response.status_code == 200
        data = response.json()
        
        # Should return a list (may be empty if no models trained)
        assert isinstance(data, list)
        
        # If models exist, check structure
        if len(data) > 0:
            model = data[0]
            assert "name" in model
            assert "version" in model
            assert "accuracy" in model
            assert "precision" in model
            assert "recall" in model
            assert "f1_score" in model
            assert "trained_at" in model


class TestHistoryEndpoint:
    """Tests for history endpoint"""
    
    def test_get_history(self):
        """Test retrieving prediction history"""
        response = client.get("/history")
        assert response.status_code == 200
        data = response.json()
        
        # Should return a list
        assert isinstance(data, list)
    
    def test_get_history_with_limit(self):
        """Test retrieving history with limit parameter"""
        response = client.get("/history?limit=10")
        assert response.status_code == 200
        data = response.json()
        
        assert isinstance(data, list)
        assert len(data) <= 10


class TestInputValidation:
    """Tests for input validation"""
    
    def test_attendance_boundary_values(self):
        """Test attendance at boundary values"""
        # Test minimum
        payload = {
            "attendance_percentage": 0.0,
            "weekly_self_study_hours": 12.0,
            "class_participation": 7.0,
            "total_score": 70.0
        }
        response = client.post("/predict", json=payload)
        assert response.status_code in [200, 404]  # 404 if no model
        
        # Test maximum
        payload["attendance_percentage"] = 100.0
        response = client.post("/predict", json=payload)
        assert response.status_code in [200, 404]
    
    def test_numeric_validation(self):
        """Test numeric values are properly validated"""
        payload = {
            "attendance_percentage": 75.5,
            "weekly_self_study_hours": 12.0,
            "class_participation": 7.0,
            "total_score": 70.0
        }
        response = client.post("/predict", json=payload)
        assert response.status_code in [200, 404]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
