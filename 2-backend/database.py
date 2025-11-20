"""
SQLite database setup for prediction history
"""
import sqlite3
from datetime import datetime
from typing import List, Dict, Optional
import json

DATABASE_PATH = "predictions.db"


def init_database():
    """Initialize database with required tables"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            weekly_self_study_hours REAL NOT NULL,
            attendance_percentage REAL NOT NULL,
            class_participation REAL NOT NULL,
            total_score REAL NOT NULL,
            prediction TEXT NOT NULL,
            probability REAL NOT NULL,
            confidence REAL NOT NULL,
            explanation TEXT,
            shap_summary TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS models (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            version TEXT NOT NULL,
            accuracy REAL,
            precision_score REAL,
            recall_score REAL,
            f1_score REAL,
            is_active BOOLEAN DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    conn.close()


def save_prediction(features: Dict, prediction_result: Dict) -> int:
    """Save prediction to database"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO predictions (
            weekly_self_study_hours, attendance_percentage, 
            class_participation, total_score,
            prediction, probability, confidence, 
            explanation, shap_summary
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        features['weekly_self_study_hours'],
        features['attendance_percentage'],
        features['class_participation'],
        features['total_score'],
        prediction_result['prediction'],
        prediction_result['probability'],
        prediction_result['confidence'],
        prediction_result['explanation'],
        json.dumps(prediction_result['shap_summary'])
    ))
    
    prediction_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return prediction_id


def get_predictions(limit: int = 50) -> List[Dict]:
    """Retrieve recent predictions from database"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT * FROM predictions 
        ORDER BY created_at DESC 
        LIMIT ?
    """, (limit,))
    
    rows = cursor.fetchall()
    conn.close()
    
    predictions = []
    for row in rows:
        pred = dict(row)
        if pred['shap_summary']:
            pred['shap_summary'] = json.loads(pred['shap_summary'])
        predictions.append(pred)
    
    return predictions


def get_statistics() -> Dict:
    """Get aggregate statistics from predictions"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT 
            COUNT(*) as total_predictions,
            AVG(attendance_percentage) as avg_attendance,
            AVG(weekly_self_study_hours) as avg_study_hours,
            AVG(probability) as avg_confidence,
            prediction,
            COUNT(*) as count
        FROM predictions
        GROUP BY prediction
    """)
    
    stats = cursor.fetchall()
    conn.close()
    
    return {
        "total_predictions": stats[0][0] if stats else 0,
        "avg_attendance": stats[0][1] if stats else 0,
        "avg_study_hours": stats[0][2] if stats else 0,
        "avg_confidence": stats[0][3] if stats else 0,
        "distribution": [
            {"prediction": row[4], "count": row[5]} 
            for row in stats
        ] if stats else []
    }


if __name__ == "__main__":
    init_database()
    print("Database initialized successfully")
