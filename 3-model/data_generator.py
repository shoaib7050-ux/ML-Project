"""
Generate synthetic student performance dataset
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set seed for reproducibility
SEED = 42
np.random.seed(SEED)

def generate_student_data(n_samples: int = 1000) -> pd.DataFrame:
    """
    Generate synthetic student performance data with realistic distributions
    """
    
    # Generate correlated features
    # Attendance (0-100%)
    attendance = np.random.beta(8, 2, n_samples) * 100
    
    # Study hours per week (0-40 hours, correlated with attendance)
    study_hours = np.random.gamma(3, 3, n_samples) + (attendance / 100) * 5
    study_hours = np.clip(study_hours, 0, 40)
    
    # Internal marks (0-100, correlated with study hours and attendance)
    internal_marks = (
        0.4 * attendance + 
        0.3 * study_hours * 2 + 
        np.random.normal(20, 10, n_samples)
    )
    internal_marks = np.clip(internal_marks, 0, 100)
    
    # Assignments submitted (0-20)
    assignments_submitted = np.random.binomial(20, attendance / 120, n_samples)
    
    # Participation score (0-10)
    participation = (
        (attendance / 100) * 5 + 
        np.random.uniform(0, 5, n_samples)
    )
    participation = np.clip(participation, 0, 10)
    
    # Generate target variable (performance grade)
    # Based on weighted combination of features
    performance_score = (
        0.25 * attendance +
        0.20 * (study_hours / 40 * 100) +
        0.30 * internal_marks +
        0.15 * (assignments_submitted / 20 * 100) +
        0.10 * (participation / 10 * 100) +
        np.random.normal(0, 5, n_samples)
    )
    
    # Convert to categorical grades
    def score_to_grade(score):
        if score >= 85:
            return 'Excellent'
        elif score >= 70:
            return 'Good'
        elif score >= 50:
            return 'Average'
        else:
            return 'Poor'
    
    performance = [score_to_grade(s) for s in performance_score]
    
    # Create DataFrame
    df = pd.DataFrame({
        'attendance': attendance.round(2),
        'study_hours': study_hours.round(2),
        'internal_marks': internal_marks.round(2),
        'assignments_submitted': assignments_submitted,
        'participation': participation.round(2),
        'performance': performance
    })
    
    # Add optional demographic features for fairness analysis
    df['gender'] = np.random.choice(['Male', 'Female', 'Other'], n_samples, p=[0.48, 0.48, 0.04])
    df['socioeconomic_status'] = np.random.choice(['Low', 'Medium', 'High'], n_samples, p=[0.3, 0.5, 0.2])
    
    return df


def generate_demo_samples() -> pd.DataFrame:
    """
    Generate 8 curated demo samples showing different edge cases
    """
    demo_data = [
        # Excellent student
        {
            'attendance': 95.0,
            'study_hours': 25.0,
            'internal_marks': 92.0,
            'assignments_submitted': 20,
            'participation': 9.5,
            'performance': 'Excellent',
            'description': 'High achiever with excellent attendance and study habits'
        },
        # Good student
        {
            'attendance': 85.0,
            'study_hours': 18.0,
            'internal_marks': 78.0,
            'assignments_submitted': 17,
            'participation': 7.5,
            'performance': 'Good',
            'description': 'Consistent performer with good work ethic'
        },
        # Average student
        {
            'attendance': 70.0,
            'study_hours': 12.0,
            'internal_marks': 60.0,
            'assignments_submitted': 14,
            'participation': 5.5,
            'performance': 'Average',
            'description': 'Moderate effort, room for improvement'
        },
        # Poor student
        {
            'attendance': 45.0,
            'study_hours': 5.0,
            'internal_marks': 35.0,
            'assignments_submitted': 8,
            'participation': 2.5,
            'performance': 'Poor',
            'description': 'Low engagement, needs intervention'
        },
        # High attendance but low study hours
        {
            'attendance': 90.0,
            'study_hours': 8.0,
            'internal_marks': 65.0,
            'assignments_submitted': 15,
            'participation': 8.0,
            'performance': 'Good',
            'description': 'Present but not studying enough outside class'
        },
        # Low attendance but high study hours (self-learner)
        {
            'attendance': 60.0,
            'study_hours': 30.0,
            'internal_marks': 85.0,
            'assignments_submitted': 19,
            'participation': 4.0,
            'performance': 'Excellent',
            'description': 'Self-motivated learner, skips classes but performs well'
        },
        # Borderline case (Good/Average)
        {
            'attendance': 75.0,
            'study_hours': 15.0,
            'internal_marks': 68.0,
            'assignments_submitted': 15,
            'participation': 6.0,
            'performance': 'Good',
            'description': 'Borderline case, could go either way'
        },
        # Improving student
        {
            'attendance': 80.0,
            'study_hours': 20.0,
            'internal_marks': 72.0,
            'assignments_submitted': 16,
            'participation': 7.0,
            'performance': 'Good',
            'description': 'Showing improvement, positive trajectory'
        }
    ]
    
    return pd.DataFrame(demo_data)


if __name__ == "__main__":
    # Generate main dataset
    print("Generating synthetic student data...")
    df = generate_student_data(n_samples=1000)
    
    # Save to CSV
    output_path = "student_data.csv"
    df.to_csv(output_path, index=False)
    print(f"✓ Saved {len(df)} samples to {output_path}")
    
    # Display statistics
    print("\nDataset Statistics:")
    print(df.describe())
    print("\nPerformance Distribution:")
    print(df['performance'].value_counts())
    
    # Generate demo samples
    demo_df = generate_demo_samples()
    demo_path = "demo_samples.json"
    demo_df.to_json(demo_path, orient='records', indent=2)
    print(f"\n✓ Saved {len(demo_df)} demo samples to {demo_path}")
    
    print("\nDemo Samples:")
    for idx, row in demo_df.iterrows():
        print(f"\n{idx + 1}. {row['description']}")
        print(f"   Attendance: {row['attendance']}%, Study: {row['study_hours']}h, "
              f"Marks: {row['internal_marks']}, Performance: {row['performance']}")
