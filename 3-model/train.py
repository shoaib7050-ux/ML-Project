import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from xgboost import XGBClassifier
import joblib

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

# 5. ENCODE TARGET (grade A/B/C etc.)
label_encoder = LabelEncoder()
df["grade"] = label_encoder.fit_transform(df["grade"])

# 6. SPLIT FEATURES + LABEL
X = df.drop("grade", axis=1)
y = df["grade"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"\nTraining set: {len(X_train)} samples")
print(f"Test set: {len(X_test)} samples")

# 7. TRY MULTIPLE MODELS
models = {
    "Random Forest": RandomForestClassifier(),
    "Gradient Boosting": GradientBoostingClassifier(),
    "XGBoost": XGBClassifier(eval_metric='mlogloss')
}

best_acc = 0
best_model = None

print("\n--- MODEL ACCURACIES ---")
for name, model in models.items():
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)
    print(f"{name}: {acc}")

    if acc > best_acc:
        best_acc = acc
        best_model = model

print(f"\n🔥 BEST MODEL: {best_model.__class__.__name__}")
print(f"🔥 BEST ACCURACY: {best_acc}")
print(f"🔥 DATASET: V3 Moderate (500k samples)")

# 8. SAVE FINAL MODEL + LABEL ENCODER in the format expected by backend
model_data = {
    'model': best_model,
    'label_encoder': label_encoder,
    'feature_names': list(X.columns)
}

# Use pickle directly with protocol 4 for better compatibility
import pickle
with open("models/student_grade_model.pkl", 'wb') as f:
    pickle.dump(model_data, f, protocol=4)

print("\nModel saved successfully!")
print(f"Feature names: {list(X.columns)}")
