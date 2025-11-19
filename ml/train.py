import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from xgboost import XGBClassifier
import joblib

# 1. LOAD CSV
df = pd.read_csv("data/student_performance.csv")


# 2. DROP student_id (not useful for prediction)
df = df.drop("student_id", axis=1)

# 3. ENCODE TARGET (grade A/B/C etc.)
label_encoder = LabelEncoder()
df["grade"] = label_encoder.fit_transform(df["grade"])

# 4. SPLIT FEATURES + LABEL
X = df.drop("grade", axis=1)
y = df["grade"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 5. TRY MULTIPLE MODELS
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

# 6. SAVE FINAL MODEL + LABEL ENCODER
# joblib.dump(best_model, "student_grade_model.pkl")
# joblib.dump(label_encoder, "grade_label_encoder.pkl")

joblib.dump(best_model, "models/student_grade_model.pkl")
joblib.dump(label_encoder, "models/grade_label_encoder.pkl")


print("\nModel saved successfully!")
