import joblib
import pandas as pd

# Load model & encoder
model = joblib.load("models/student_grade_model.pkl")
le = joblib.load("models/grade_label_encoder.pkl")

# Example input
sample = pd.DataFrame([{
    "weekly_self_study_hours": 10.5,
    "attendance_percentage": 85.3,
    "class_participation": 5.0,
    "total_score": 92.0
}])

pred = model.predict(sample)
grade = le.inverse_transform(pred)

print("🎓 Predicted grade:", grade[0])
