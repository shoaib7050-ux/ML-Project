"""
Generate student performance dataset with assignments_submitted field
"""
import pandas as pd
import numpy as np

# Set seed for reproducibility
np.random.seed(42)

def generate_student_data(n_samples=1000000):
    """Generate synthetic student data with 5 features"""
    
    # Generate correlated features
    # Attendance (0-100%)
    attendance = np.random.beta(8, 2, n_samples) * 100
    
    # Study hours per week (0-40 hours, correlated with attendance)
    study_hours = np.random.gamma(3, 3, n_samples) + (attendance / 100) * 5
    study_hours = np.clip(study_hours, 0, 40)
    
    # Assignments submitted (0-20, correlated with study hours and attendance)
    assignments = np.random.binomial(20, (attendance / 100 + study_hours / 40) / 2, n_samples)
    assignments = np.clip(assignments, 0, 20)
    
    # Class participation (0-10, correlated with attendance)
    participation = (attendance / 100) * 5 + np.random.uniform(0, 5, n_samples)
    participation = np.clip(participation, 0, 10)
    
    # Total score (0-100, weighted combination of all factors)
    total_score = (
        0.25 * attendance +
        0.20 * (study_hours / 40 * 100) +
        0.25 * (assignments / 20 * 100) +
        0.20 * (participation / 10 * 100) +
        np.random.normal(10, 8, n_samples)
    )
    total_score = np.clip(total_score, 0, 100)
    
    # Generate grades based on total score
    def score_to_grade(score):
        if score >= 90:
            return 'A'
        elif score >= 80:
            return 'B'
        elif score >= 70:
            return 'C'
        elif score >= 60:
            return 'D'
        else:
            return 'F'
    
    grades = [score_to_grade(s) for s in total_score]
    
    # Create DataFrame
    df = pd.DataFrame({
        'student_id': range(1, n_samples + 1),
        'weekly_self_study_hours': study_hours.round(1),
        'attendance_percentage': attendance.round(1),
        'assignments_submitted': assignments,
        'class_participation': participation.round(1),
        'total_score': total_score.round(1),
        'grade': grades
    })
    
    return df


if __name__ == "__main__":
    import os
    
    print("Generating student data with assignments_submitted field...")
    df = generate_student_data(n_samples=1000000)
    
    # Create data directory if it doesn't exist
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(script_dir, "data")
    os.makedirs(data_dir, exist_ok=True)
    
    output_path = os.path.join(data_dir, "student_performance.csv")
    df.to_csv(output_path, index=False)
    
    print(f"✓ Generated {len(df)} samples")
    print(f"✓ Saved to {output_path}")
    print(f"\nColumns: {df.columns.tolist()}")
    print(f"\nFirst 5 rows:")
    print(df.head())
    print(f"\nGrade distribution:")
    print(df['grade'].value_counts().sort_index())
    print(f"\nDataset statistics:")
    print(df.describe())
