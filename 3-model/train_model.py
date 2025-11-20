"""
Train student performance prediction model
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report
from sklearn.preprocessing import LabelEncoder
import pickle
import json
import os
from datetime import datetime

# Paths
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(SCRIPT_DIR, "data", "student_training_dataset_V3_moderate_500k.csv")
MODEL_DIR = os.path.join(SCRIPT_DIR, "..", "backend", "models")
os.makedirs(MODEL_DIR, exist_ok=True)

def train_model():
    """Train and save the best model"""
    
    print("Loading data...")
    df = pd.read_csv(DATA_PATH)
    
    print(f"Dataset shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    
    # Map dataset columns to API field names
    column_mapping = {
        'weekly_self_study': 'weekly_self_study_hours',
        'attendance_perc': 'attendance_percentage',
        'assignments_submitted': 'assignments_submitted',
        'class_participation': 'class_participation',
        'total_score': 'total_score'
    }
    
    # Rename columns to match API
    for old_col, new_col in column_mapping.items():
        if old_col in df.columns and old_col != new_col:
            df = df.rename(columns={old_col: new_col})
    
    # Define features - MUST match what the API sends
    feature_columns = [
        'weekly_self_study_hours',
        'attendance_percentage',
        'assignments_submitted',
        'class_participation',
        'total_score'
    ]
    
    # Check if all required columns exist
    missing_cols = [col for col in feature_columns if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")
    
    # Prepare features and target
    X = df[feature_columns]
    y = df['grade']
    
    print(f"\nFeatures shape (before cleaning): {X.shape}")
    print(f"Features: {feature_columns}")
    
    # Check for missing values
    missing_counts = X.isnull().sum()
    if missing_counts.any():
        print(f"\nMissing values found:")
        for col, count in missing_counts[missing_counts > 0].items():
            print(f"  {col}: {count} ({count/len(X)*100:.2f}%)")
        
        # Fill missing values with median
        print("\nFilling missing values with median...")
        X = X.fillna(X.median())
    
    # Remove any rows with missing target values
    valid_mask = y.notna()
    X = X[valid_mask]
    y = y[valid_mask]
    
    print(f"\nFeatures shape (after cleaning): {X.shape}")
    print(f"Target classes: {y.unique()}")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"\nTrain size: {len(X_train)}, Test size: {len(X_test)}")
    
    # Train multiple models
    models = {
        'LogisticRegression': LogisticRegression(max_iter=1000, random_state=42),
        'RandomForest': RandomForestClassifier(n_estimators=100, random_state=42),
        'GradientBoosting': GradientBoostingClassifier(n_estimators=100, random_state=42)
    }
    
    best_model = None
    best_model_name = None
    best_accuracy = 0
    
    print("\n" + "="*60)
    print("TRAINING MODELS")
    print("="*60)
    
    for name, model in models.items():
        print(f"\nTraining {name}...")
        model.fit(X_train, y_train)
        
        # Predictions
        y_pred = model.predict(X_test)
        
        # Metrics
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
        recall = recall_score(y_test, y_pred, average='weighted', zero_division=0)
        f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)
        
        print(f"  Accuracy:  {accuracy:.4f}")
        print(f"  Precision: {precision:.4f}")
        print(f"  Recall:    {recall:.4f}")
        print(f"  F1 Score:  {f1:.4f}")
        
        if accuracy > best_accuracy:
            best_accuracy = accuracy
            best_model = model
            best_model_name = name
    
    print("\n" + "="*60)
    print(f"BEST MODEL: {best_model_name}")
    print(f"ACCURACY: {best_accuracy:.4f}")
    print("="*60)
    
    # Save the best model
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    model_filename = f"best_model_{timestamp}.pkl"
    model_path = os.path.join(MODEL_DIR, model_filename)
    
    model_data = {
        'model': best_model,
        'feature_names': feature_columns,
        'model_type': best_model_name,
        'classes': best_model.classes_.tolist(),
        'trained_at': datetime.now().isoformat()
    }
    
    with open(model_path, 'wb') as f:
        pickle.dump(model_data, f)
    
    print(f"\nModel saved to: {model_path}")
    
    # Update model registry
    registry_path = os.path.join(MODEL_DIR, "model_registry.json")
    
    # Calculate final metrics on test set
    y_pred_final = best_model.predict(X_test)
    final_accuracy = accuracy_score(y_test, y_pred_final)
    final_precision = precision_score(y_test, y_pred_final, average='weighted', zero_division=0)
    final_recall = recall_score(y_test, y_pred_final, average='weighted', zero_division=0)
    final_f1 = f1_score(y_test, y_pred_final, average='weighted', zero_division=0)
    
    registry = {
        'active_model': model_filename,
        'models': {
            best_model_name: {
                'filename': model_filename,
                'version': '1.0',
                'accuracy': final_accuracy,
                'precision': final_precision,
                'recall': final_recall,
                'f1_score': final_f1,
                'trained_at': datetime.now().isoformat(),
                'feature_names': feature_columns,
                'n_features': len(feature_columns)
            }
        }
    }
    
    with open(registry_path, 'w') as f:
        json.dump(registry, f, indent=2)
    
    print(f"Model registry updated: {registry_path}")
    
    # Print classification report
    print("\n" + "="*60)
    print("CLASSIFICATION REPORT")
    print("="*60)
    print(classification_report(y_test, y_pred_final))
    
    return model_path


if __name__ == "__main__":
    try:
        model_path = train_model()
        print("\n✓ Training completed successfully!")
        print(f"✓ Model ready for predictions")
    except Exception as e:
        print(f"\n✗ Training failed: {str(e)}")
        import traceback
        traceback.print_exc()
