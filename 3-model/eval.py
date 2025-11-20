"""
Model evaluation with detailed metrics, visualizations, and fairness checks
"""
import pandas as pd
import numpy as np
import pickle
import json
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    confusion_matrix, classification_report, 
    roc_auc_score, roc_curve, auc
)
from sklearn.preprocessing import label_binarize
from sklearn.calibration import calibration_curve
import warnings
warnings.filterwarnings('ignore')


def load_model_and_data(model_path: str, data_path: str = "student_data.csv"):
    """Load trained model and test data"""
    print(f"Loading model from {model_path}...")
    with open(model_path, 'rb') as f:
        model_data = pickle.load(f)
    
    print(f"Loading data from {data_path}...")
    df = pd.read_csv(data_path)
    
    feature_columns = model_data['feature_names']
    X = df[feature_columns]
    
    # Encode labels
    label_encoder = model_data['label_encoder']
    y = label_encoder.transform(df['performance'])
    
    # Split data (same split as training)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    return model_data, X_test, y_test, df, label_encoder


def plot_confusion_matrix(y_true, y_pred, classes, output_path="confusion_matrix.png"):
    """Generate and save confusion matrix plot"""
    cm = confusion_matrix(y_true, y_pred)
    
    plt.figure(figsize=(10, 8))
    sns.heatmap(
        cm, annot=True, fmt='d', cmap='Blues',
        xticklabels=classes, yticklabels=classes
    )
    plt.title('Confusion Matrix', fontsize=16, fontweight='bold')
    plt.ylabel('True Label', fontsize=12)
    plt.xlabel('Predicted Label', fontsize=12)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"✓ Confusion matrix saved to {output_path}")


def plot_roc_curves(model, X_test, y_test, classes, output_path="roc_curves.png"):
    """Generate and save ROC curves for multi-class classification"""
    # Binarize the output
    y_test_bin = label_binarize(y_test, classes=range(len(classes)))
    n_classes = y_test_bin.shape[1]
    
    # Get predictions
    if hasattr(model, 'scaler') and model['scaler'] is not None:
        X_test_scaled = model['scaler'].transform(X_test)
        y_score = model['model'].predict_proba(X_test_scaled)
    else:
        y_score = model['model'].predict_proba(X_test)
    
    # Compute ROC curve and ROC area for each class
    fpr = dict()
    tpr = dict()
    roc_auc = dict()
    
    for i in range(n_classes):
        fpr[i], tpr[i], _ = roc_curve(y_test_bin[:, i], y_score[:, i])
        roc_auc[i] = auc(fpr[i], tpr[i])
    
    # Plot ROC curves
    plt.figure(figsize=(10, 8))
    colors = ['blue', 'red', 'green', 'orange', 'purple']
    
    for i, color in zip(range(n_classes), colors[:n_classes]):
        plt.plot(
            fpr[i], tpr[i], color=color, lw=2,
            label=f'{classes[i]} (AUC = {roc_auc[i]:.2f})'
        )
    
    plt.plot([0, 1], [0, 1], 'k--', lw=2, label='Random Classifier')
    plt.xlim([0.0, 1.0])
    plt.ylim([0.0, 1.05])
    plt.xlabel('False Positive Rate', fontsize=12)
    plt.ylabel('True Positive Rate', fontsize=12)
    plt.title('ROC Curves - Multi-class Classification', fontsize=16, fontweight='bold')
    plt.legend(loc="lower right", fontsize=10)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"✓ ROC curves saved to {output_path}")
    
    return roc_auc


def plot_calibration_curve(model, X_test, y_test, output_path="calibration_plot.png"):
    """Generate and save calibration plot"""
    # Get predictions
    if hasattr(model, 'scaler') and model['scaler'] is not None:
        X_test_scaled = model['scaler'].transform(X_test)
        y_prob = model['model'].predict_proba(X_test_scaled)
    else:
        y_prob = model['model'].predict_proba(X_test)
    
    # For multi-class, we'll plot calibration for each class
    n_classes = y_prob.shape[1]
    
    plt.figure(figsize=(10, 8))
    
    for i in range(n_classes):
        # Create binary labels for this class
        y_binary = (y_test == i).astype(int)
        
        # Calculate calibration curve
        fraction_of_positives, mean_predicted_value = calibration_curve(
            y_binary, y_prob[:, i], n_bins=10, strategy='uniform'
        )
        
        plt.plot(
            mean_predicted_value, fraction_of_positives,
            marker='o', linewidth=2, label=f'Class {i}'
        )
    
    plt.plot([0, 1], [0, 1], 'k--', linewidth=2, label='Perfect Calibration')
    plt.xlabel('Mean Predicted Probability', fontsize=12)
    plt.ylabel('Fraction of Positives', fontsize=12)
    plt.title('Calibration Plot', fontsize=16, fontweight='bold')
    plt.legend(loc='lower right', fontsize=10)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"✓ Calibration plot saved to {output_path}")


def fairness_analysis(df, y_test, y_pred, test_indices, output_path="fairness_report.txt"):
    """Perform fairness analysis across demographic groups"""
    print("\nPerforming fairness analysis...")
    
    # Get test data with predictions
    test_df = df.iloc[test_indices].copy()
    test_df['y_true'] = y_test
    test_df['y_pred'] = y_pred
    
    fairness_report = []
    fairness_report.append("="*80)
    fairness_report.append("FAIRNESS ANALYSIS")
    fairness_report.append("="*80)
    
    # Check if demographic columns exist
    demographic_cols = ['gender', 'socioeconomic_status']
    available_cols = [col for col in demographic_cols if col in test_df.columns]
    
    if not available_cols:
        fairness_report.append("\nNo demographic columns found for fairness analysis.")
    else:
        for col in available_cols:
            fairness_report.append(f"\n{col.upper()} Analysis:")
            fairness_report.append("-" * 40)
            
            for group in test_df[col].unique():
                group_data = test_df[test_df[col] == group]
                accuracy = (group_data['y_true'] == group_data['y_pred']).mean()
                
                fairness_report.append(f"\n  {group}:")
                fairness_report.append(f"    Sample size: {len(group_data)}")
                fairness_report.append(f"    Accuracy: {accuracy:.4f}")
                
                # Performance distribution
                perf_dist = group_data['y_pred'].value_counts(normalize=True)
                fairness_report.append(f"    Prediction distribution:")
                for pred_class, ratio in perf_dist.items():
                    fairness_report.append(f"      Class {pred_class}: {ratio:.2%}")
    
    fairness_report.append("\n" + "="*80)
    
    # Save report
    report_text = "\n".join(fairness_report)
    with open(output_path, 'w') as f:
        f.write(report_text)
    
    print(f"✓ Fairness report saved to {output_path}")
    print(report_text)


def generate_evaluation_report(model_data, X_test, y_test, classes, output_dir="."):
    """Generate comprehensive evaluation report"""
    model = model_data['model']
    scaler = model_data.get('scaler')
    
    # Make predictions
    if scaler is not None:
        X_test_scaled = scaler.transform(X_test)
        y_pred = model.predict(X_test_scaled)
    else:
        y_pred = model.predict(X_test)
    
    print("\n" + "="*80)
    print("CLASSIFICATION REPORT")
    print("="*80)
    print(classification_report(y_test, y_pred, target_names=classes))
    
    # Generate visualizations
    plot_confusion_matrix(y_test, y_pred, classes, f"{output_dir}/confusion_matrix.png")
    roc_auc = plot_roc_curves(model_data, X_test, y_test, classes, f"{output_dir}/roc_curves.png")
    plot_calibration_curve(model_data, X_test, y_test, f"{output_dir}/calibration_plot.png")
    
    # Calculate overall metrics
    print("\n" + "="*80)
    print("OVERALL METRICS")
    print("="*80)
    print(f"Model: {model_data['model_name']}")
    print(f"Accuracy: {model_data['metrics']['accuracy']:.4f}")
    print(f"Precision: {model_data['metrics']['precision']:.4f}")
    print(f"Recall: {model_data['metrics']['recall']:.4f}")
    print(f"F1 Score: {model_data['metrics']['f1_score']:.4f}")
    
    if roc_auc:
        avg_auc = np.mean(list(roc_auc.values()))
        print(f"Average ROC AUC: {avg_auc:.4f}")
    
    return y_pred


def main():
    """Main evaluation pipeline"""
    print("="*80)
    print("Student Performance Predictor - Model Evaluation")
    print("="*80)
    
    # Find latest model
    import os
    import glob
    
    model_dir = "../backend/models"
    model_files = glob.glob(os.path.join(model_dir, "best_model_*.pkl"))
    
    if not model_files:
        print("Error: No trained model found. Please run train.py first.")
        return
    
    latest_model = max(model_files, key=os.path.getctime)
    
    # Load model and data
    model_data, X_test, y_test, df, label_encoder = load_model_and_data(
        latest_model, "student_data.csv"
    )
    
    classes = label_encoder.classes_
    
    # Generate evaluation report
    y_pred = generate_evaluation_report(model_data, X_test, y_test, classes)
    
    # Fairness analysis
    test_indices = X_test.index
    fairness_analysis(df, y_test, y_pred, test_indices)
    
    print("\n" + "="*80)
    print("Evaluation completed successfully!")
    print("="*80)


if __name__ == "__main__":
    main()
