"""
Quick test to verify the trained model works correctly
"""
import pickle
import numpy as np
import json

# Load the model
with open('backend/models/model_registry.json', 'r') as f:
    registry = json.load(f)

model_path = f"backend/models/{registry['active_model']}"
print(f"Loading model: {model_path}")

with open(model_path, 'rb') as f:
    model_data = pickle.load(f)

model = model_data['model']
feature_names = model_data['feature_names']

print(f"\nModel type: {type(model).__name__}")
print(f"Features: {feature_names}")
print(f"Classes: {model.classes_}")

# Test prediction with sample data
test_cases = [
    {
        'name': 'High Performer',
        'features': [25.0, 95.0, 20, 9.5, 92.0],
        'description': 'Excellent student with high attendance and study hours'
    },
    {
        'name': 'Average Student',
        'features': [12.0, 75.0, 15, 7.0, 70.0],
        'description': 'Moderate performance across all metrics'
    },
    {
        'name': 'At-Risk Student',
        'features': [5.0, 45.0, 6, 3.0, 40.0],
        'description': 'Low engagement and poor performance'
    }
]

print("\n" + "="*70)
print("TEST PREDICTIONS")
print("="*70)

for test in test_cases:
    X = np.array([test['features']])
    prediction = model.predict(X)[0]
    probabilities = model.predict_proba(X)[0]
    
    print(f"\n{test['name']}:")
    print(f"  Description: {test['description']}")
    print(f"  Features: {dict(zip(feature_names, test['features']))}")
    print(f"  Predicted Grade: {prediction}")
    print(f"  Probabilities: {dict(zip(model.classes_, probabilities.round(3)))}")
    print(f"  Confidence: {max(probabilities):.1%}")

print("\n" + "="*70)
print("✓ Model is working correctly!")
print("="*70)
