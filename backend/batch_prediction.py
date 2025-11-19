"""
Batch prediction and at-risk detection for student cohorts
"""
import pandas as pd
import numpy as np
from typing import List, Dict, Any, Tuple
from datetime import datetime
import pickle
import os


class AtRiskDetector:
    """Detect at-risk students based on predictions"""
    
    # Grade thresholds
    GRADE_MAPPING = {
        'A': 4.0,
        'B': 3.0,
        'C': 2.0,
        'D': 1.0,
        'F': 0.0
    }
    
    AT_RISK_GRADES = {'C', 'D', 'F'}
    LOW_CONFIDENCE_THRESHOLD = 0.6
    
    @staticmethod
    def classify_risk(predicted_grade: str, max_probability: float) -> Dict[str, Any]:
        """
        Classify student risk level
        
        Returns:
            dict with risk_level, reasons, and recommendations
        """
        reasons = []
        risk_level = "Low"
        
        # Check grade-based risk
        if predicted_grade in AtRiskDetector.AT_RISK_GRADES:
            reasons.append(f"Predicted grade {predicted_grade}")
            risk_level = "High"
        
        # Check confidence-based risk
        if max_probability < AtRiskDetector.LOW_CONFIDENCE_THRESHOLD:
            reasons.append(f"Low prediction confidence ({max_probability:.1%})")
            if risk_level == "Low":
                risk_level = "Medium"
        
        # Generate recommendations
        recommendations = AtRiskDetector._generate_recommendations(
            predicted_grade, max_probability, reasons
        )
        
        return {
            "risk_level": risk_level,
            "is_at_risk": risk_level in ["Medium", "High"],
            "reasons": reasons,
            "recommendations": recommendations
        }
    
    @staticmethod
    def _generate_recommendations(grade: str, confidence: float, reasons: List[str]) -> List[str]:
        """Generate intervention recommendations"""
        recommendations = []
        
        if grade in ['D', 'F']:
            recommendations.append("Schedule immediate one-on-one meeting")
            recommendations.append("Assign peer tutor or study group")
            recommendations.append("Create personalized study plan")
        elif grade == 'C':
            recommendations.append("Monitor progress closely")
            recommendations.append("Recommend additional practice materials")
        
        if confidence < 0.5:
            recommendations.append("Collect more data points for accurate assessment")
        
        return recommendations


class BatchPredictor:
    """Handle batch predictions for student cohorts"""
    
    REQUIRED_COLUMNS = [
        'weekly_self_study_hours',
        'attendance_percentage',
        'class_participation',
        'total_score'
    ]
    
    OPTIONAL_COLUMNS = [
        'student_id',
        'name',
        'email',
        'cohort',
        'gender',
        'module',
        'cohort_year'
    ]
    
    def __init__(self, model_path: str):
        """Initialize with trained model"""
        with open(model_path, 'rb') as f:
            self.model_data = pickle.load(f)
        self.model = self.model_data['model']
        self.scaler = self.model_data.get('scaler')
        self.label_encoder = self.model_data.get('label_encoder')
    
    def validate_csv(self, df: pd.DataFrame) -> Tuple[bool, List[str]]:
        """
        Validate uploaded CSV
        
        Returns:
            (is_valid, error_messages)
        """
        errors = []
        
        # Check required columns
        missing_cols = set(self.REQUIRED_COLUMNS) - set(df.columns)
        if missing_cols:
            errors.append(f"Missing required columns: {', '.join(missing_cols)}")
        
        # Check data types and ranges
        if not errors:
            for col in self.REQUIRED_COLUMNS:
                if col in df.columns:
                    # Check numeric
                    if not pd.api.types.is_numeric_dtype(df[col]):
                        errors.append(f"Column '{col}' must be numeric")
                    
                    # Check ranges
                    if col == 'attendance_percentage':
                        if (df[col] < 0).any() or (df[col] > 100).any():
                            errors.append(f"'{col}' must be between 0 and 100")
                    elif col == 'weekly_self_study_hours':
                        if (df[col] < 0).any() or (df[col] > 40).any():
                            errors.append(f"'{col}' must be between 0 and 40")
                    elif col == 'class_participation':
                        if (df[col] < 0).any() or (df[col] > 10).any():
                            errors.append(f"'{col}' must be between 0 and 10")
                    elif col == 'total_score':
                        if (df[col] < 0).any() or (df[col] > 100).any():
                            errors.append(f"'{col}' must be between 0 and 100")
        
        return len(errors) == 0, errors
    
    def predict_batch(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Run predictions on batch of students
        
        Returns:
            DataFrame with predictions and risk assessments
        """
        # Extract features
        X = df[self.REQUIRED_COLUMNS].values
        
        # Scale if needed
        if self.scaler:
            X = self.scaler.transform(X)
        
        # Predict
        predictions = self.model.predict(X)
        probabilities = self.model.predict_proba(X)
        
        # Decode labels if needed
        if self.label_encoder:
            predicted_grades = self.label_encoder.inverse_transform(predictions)
        else:
            predicted_grades = predictions
        
        # Get max probability for each prediction
        max_probs = probabilities.max(axis=1)
        
        # Create results dataframe
        results = df.copy()
        results['predicted_grade'] = predicted_grades
        results['confidence'] = max_probs
        
        # Add probability for each class
        if self.label_encoder:
            for idx, class_name in enumerate(self.label_encoder.classes_):
                results[f'prob_{class_name}'] = probabilities[:, idx]
        
        # Classify risk for each student
        risk_data = [
            AtRiskDetector.classify_risk(grade, prob)
            for grade, prob in zip(predicted_grades, max_probs)
        ]
        
        results['risk_level'] = [r['risk_level'] for r in risk_data]
        results['is_at_risk'] = [r['is_at_risk'] for r in risk_data]
        results['risk_reasons'] = ['; '.join(r['reasons']) if r['reasons'] else 'None' for r in risk_data]
        results['recommendations'] = ['; '.join(r['recommendations']) if r['recommendations'] else 'None' for r in risk_data]
        
        # Add timestamp
        results['prediction_date'] = datetime.now().isoformat()
        
        return results
    
    def compute_kpis(self, results: pd.DataFrame) -> Dict[str, Any]:
        """
        Compute class-level KPIs
        
        Returns:
            Dictionary of KPIs
        """
        total_students = len(results)
        
        # Pass rate (A or B grades)
        pass_grades = {'A', 'B'}
        pass_count = results['predicted_grade'].isin(pass_grades).sum()
        pass_rate = (pass_count / total_students * 100) if total_students > 0 else 0
        
        # At-risk statistics
        at_risk_count = results['is_at_risk'].sum()
        at_risk_rate = (at_risk_count / total_students * 100) if total_students > 0 else 0
        
        # Average performance
        avg_total_score = results['total_score'].mean()
        avg_attendance = results['attendance_percentage'].mean()
        avg_study_hours = results['weekly_self_study_hours'].mean()
        avg_participation = results['class_participation'].mean()
        
        # Grade distribution
        grade_distribution = results['predicted_grade'].value_counts().to_dict()
        
        # Risk level distribution
        risk_distribution = results['risk_level'].value_counts().to_dict()
        
        # Confidence statistics
        avg_confidence = results['confidence'].mean()
        low_confidence_count = (results['confidence'] < 0.6).sum()
        
        return {
            "total_students": int(total_students),
            "pass_count": int(pass_count),
            "pass_rate": float(pass_rate),
            "at_risk_count": int(at_risk_count),
            "at_risk_rate": float(at_risk_rate),
            "avg_total_score": float(avg_total_score),
            "avg_attendance": float(avg_attendance),
            "avg_study_hours": float(avg_study_hours),
            "avg_participation": float(avg_participation),
            "avg_confidence": float(avg_confidence),
            "low_confidence_count": int(low_confidence_count),
            "grade_distribution": grade_distribution,
            "risk_distribution": risk_distribution,
            "timestamp": datetime.now().isoformat()
        }
    
    def get_at_risk_students(self, results: pd.DataFrame, limit: int = None) -> List[Dict]:
        """
        Get list of at-risk students with details
        
        Returns:
            List of student dictionaries
        """
        at_risk = results[results['is_at_risk'] == True].copy()
        
        # Sort by risk level (High first) and confidence (low first)
        risk_order = {'High': 0, 'Medium': 1, 'Low': 2}
        at_risk['risk_order'] = at_risk['risk_level'].map(risk_order)
        at_risk = at_risk.sort_values(['risk_order', 'confidence'])
        
        if limit:
            at_risk = at_risk.head(limit)
        
        # Convert to list of dicts
        students = []
        for _, row in at_risk.iterrows():
            student = {
                'student_id': row.get('student_id', 'N/A'),
                'name': row.get('name', 'N/A'),
                'email': row.get('email', 'N/A'),
                'predicted_grade': row['predicted_grade'],
                'confidence': float(row['confidence']),
                'risk_level': row['risk_level'],
                'risk_reasons': row['risk_reasons'],
                'recommendations': row['recommendations'],
                'attendance_percentage': float(row['attendance_percentage']),
                'weekly_self_study_hours': float(row['weekly_self_study_hours']),
                'class_participation': float(row['class_participation']),
                'total_score': float(row['total_score']),
                'cohort': row.get('cohort', 'N/A'),
                'module': row.get('module', 'N/A')
            }
            students.append(student)
        
        return students
