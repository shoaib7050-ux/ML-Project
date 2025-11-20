import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
import pickle

# 1. LOAD CSV - Using V3 moderate dataset
df = pd.read_csv("data/student_training_dataset_V3_moderate_500k.csv")

print(f"Loaded {len(df)} samples from V3 moderate dataset")
print(f"Columns: {df.columns.tolist()}")

# 2. DROP student_id and student_name (not useful for prediction)
df = df.drop(["student_id", "student_name"], axis=1)

# 3. Rename columns to match API expectations
df = df.rename(columns={
    "weekly_self_study": "weekly_self_study_hours",
    "attendance_perc": "attendance_percentage"
})

# 4. Handle missing values
print(f"\nMissing values before cleaning:")
print(df.isnull().sum())

# Drop rows with missing values
df = df.dropna()
print(f"\nDataset size after removing NaN: {len(df)} samples")

# 5. Check grade distribution BEFORE encoding
print(f"\nGrade distribution in dataset:")
print(df["grade"].value_counts().sort_index())

# 6. IMPORTANT: Keep grades as strings (A, B, C, D, F) - DO NOT encode to numbers
# The backend expects string grades for risk detection
print(f"\nUnique grades: {sorted(df['grade'].unique())}")

# 7. SPLIT FEATURES + LABEL
X = df.drop("grade", axis=1)
y = df["grade"]  # Keep as strings!

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print(f"\nTraining set: {len(X_train)} samples")
print(f"Test set: {len(X_test)} samples")
print(f"\nTraining grade distribution:")
print(y_train.value_counts().sort_index())

# 8. TRY MULTIPLE MODELS (RandomForest and LogisticRegression as requested)
models = {
    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        min_samples_split=10,
        min_samples_leaf=5,
        random_state=42,
        class_weight='balanced'  # Handle class imbalance
    ),
    "Logistic Regression": LogisticRegression(
        max_iter=1000,
        random_state=42,
        class_weight='balanced',
        multi_class='multinomial'
    )
}

best_acc = 0
best_model = None
best_model_name = None

print("\n" + "="*60)
print("MODEL TRAINING AND EVALUATION")
print("="*60)

for name, model in models.items():
    print(f"\n--- {name} ---")
    model.fit(X_train, y_train)
    
    # Predictions
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    
    print(f"Accuracy: {acc:.4f}")
    
    # Detailed classification report
    print(f"\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    # Confusion matrix
    print(f"\nConfusion Matrix:")
    cm = confusion_matrix(y_test, y_pred, labels=['A', 'B', 'C', 'D', 'F'])
    print(cm)
    
    # Check predictions distribution
    pred_dist = pd.Series(y_pred).value_counts().sort_index()
    print(f"\nPrediction distribution:")
    print(pred_dist)
    
    # Calculate at-risk rate (C, D, F grades)
    at_risk_grades = ['C', 'D', 'F']
    at_risk_count = sum(1 for grade in y_pred if grade in at_risk_grades)
    at_risk_rate = (at_risk_count / len(y_pred)) * 100
    print(f"\nAt-risk students: {at_risk_count}/{len(y_pred)} ({at_risk_rate:.1f}%)")
    
    if acc > best_acc:
        best_acc = acc
        best_model = model
        best_model_name = name

print("\n" + "="*60)
print(f"🔥 BEST MODEL: {best_model_name}")
print(f"🔥 BEST ACCURACY: {best_acc:.4f}")
print(f"🔥 DATASET: V3 Moderate (500k samples)")
print("="*60)

# 9. SAVE FINAL MODEL (NO label encoder - we keep string grades!)
model_data = {
    'model': best_model,
    'label_encoder': None,  # No encoding needed
    'feature_names': list(X.columns)
}

# Use pickle with protocol 4 for compatibility
with open("models/student_grade_model.pkl", 'wb') as f:
    pickle.dump(model_data, f, protocol=4)

print("\n✓ Model saved successfully!")
print(f"✓ Feature names: {list(X.columns)}")
print(f"✓ Model predicts string grades: {sorted(best_model.classes_)}")

# 10. Copy to backend directory
import shutil
shutil.copy("models/student_grade_model.pkl", "../2-backend/models/student_grade_model.pkl")
print("\n✓ Model copied to backend directory!")
