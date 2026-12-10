"""
Machine Learning Training Pipeline for Water Quality Index (WQI) Prediction
and Contamination Hotspot Classification.
Part of the 90% Project Completion Milestone.
"""

import os
import json
import joblib
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score, KFold
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor, RandomForestClassifier
from sklearn.linear_model import Ridge
from sklearn.svm import SVR
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error, accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
DATA_FILE = os.path.join(DATA_DIR, "cleaned_water_quality.csv")
MODEL_OUTPUT = os.path.join(DATA_DIR, "best_wqi_model.pkl")
METRICS_OUTPUT = os.path.join(DATA_DIR, "ml_model_artifacts.json")

def train_models():
    print("Loading data from:", DATA_FILE)
    df = pd.read_csv(DATA_FILE)
    
    # Filter valid rows
    features = ['temperature', 'dissolved_oxygen', 'ph', 'conductivity', 'bod', 'nitrate']
    target_reg = 'wqi'
    target_clf = 'is_hotspot'
    
    # Drop rows where target or key features are missing
    df_clean = df.dropna(subset=[target_reg, target_clf] + features).copy()
    print(f"Dataset for ML training: {len(df_clean)} samples.")

    X = df_clean[features]
    y_reg = df_clean[target_reg]
    y_clf = df_clean[target_clf]

    # Train-test split (80/20)
    X_train, X_test, y_train, y_test = train_test_split(X, y_reg, test_size=0.20, random_state=42)
    _, _, y_clf_train, y_clf_test = train_test_split(X, y_clf, test_size=0.20, random_state=42)

    # 1. Regression Models Comparison
    models = {
        "Random Forest Regressor": RandomForestRegressor(n_estimators=100, max_depth=12, random_state=42),
        "Gradient Boosting Regressor": GradientBoostingRegressor(n_estimators=100, learning_rate=0.1, max_depth=5, random_state=42),
        "Ridge Regression (L2 Baseline)": Ridge(alpha=1.0),
        "Support Vector Regressor (SVR)": SVR(kernel='rbf', C=10.0, epsilon=0.2)
    }

    results = {}
    best_model_name = None
    best_r2 = -1.0
    best_model_obj = None

    kf = KFold(n_splits=5, shuffle=True, random_state=42)

    for name, model in models.items():
        # Fit on training set
        model.fit(X_train, y_train)
        preds = model.predict(X_test)

        r2 = r2_score(y_test, preds)
        mae = mean_absolute_error(y_test, preds)
        rmse = np.sqrt(mean_squared_error(y_test, preds))

        # 5-fold cross-validation on full dataset
        cv_scores = cross_val_score(model, X, y_reg, cv=kf, scoring='r2')

        results[name] = {
            "r2_test": round(r2, 4),
            "mae_test": round(mae, 4),
            "rmse_test": round(rmse, 4),
            "cv_r2_mean": round(cv_scores.mean(), 4),
            "cv_r2_std": round(cv_scores.std(), 4)
        }

        print(f"[{name}] R2: {r2:.4f} | MAE: {mae:.4f} | RMSE: {rmse:.4f} | 5-Fold CV: {cv_scores.mean():.4f} +/- {cv_scores.std():.4f}")

        if r2 > best_r2:
            best_r2 = r2
            best_model_name = name
            best_model_obj = model

    # Save best regression model
    joblib.dump(best_model_obj, MODEL_OUTPUT)
    print(f"\nBest model: {best_model_name} with R2 = {best_r2:.4f} saved to {MODEL_OUTPUT}")

    # Feature importances for tree-based best model
    feature_importance = {}
    if hasattr(best_model_obj, 'feature_importances_'):
        for feat, imp in zip(features, best_model_obj.feature_importances_):
            feature_importance[feat] = round(float(imp), 4)

    # 2. Classification Model for Hotspot Prediction
    clf = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
    clf.fit(X_train, y_clf_train)
    clf_preds = clf.predict(X_test)
    clf_probs = clf.predict_proba(X_test)[:, 1]

    clf_metrics = {
        "accuracy": round(accuracy_score(y_clf_test, clf_preds), 4),
        "precision": round(precision_score(y_clf_test, clf_preds), 4),
        "recall": round(recall_score(y_clf_test, clf_preds), 4),
        "f1_score": round(f1_score(y_clf_test, clf_preds), 4),
        "roc_auc": round(roc_auc_score(y_clf_test, clf_probs), 4)
    }
    print(f"\n[Hotspot Classifier] Accuracy: {clf_metrics['accuracy']:.4f} | Precision: {clf_metrics['precision']:.4f} | Recall: {clf_metrics['recall']:.4f} | F1: {clf_metrics['f1_score']:.4f} | AUC: {clf_metrics['roc_auc']:.4f}")

    # 3. In-Situ Rapid Sensing Model (Without BOD)
    # Predicting WQI when BOD laboratory test (5 days incubation) is unavailable!
    rapid_features = ['temperature', 'dissolved_oxygen', 'ph', 'conductivity', 'nitrate']
    X_rapid = df_clean[rapid_features]
    X_r_train, X_r_test, y_r_train, y_r_test = train_test_split(X_rapid, y_reg, test_size=0.20, random_state=42)
    
    rf_rapid = RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)
    rf_rapid.fit(X_r_train, y_r_train)
    rapid_preds = rf_rapid.predict(X_r_test)
    rapid_r2 = r2_score(y_r_test, rapid_preds)
    rapid_mae = mean_absolute_error(y_r_test, rapid_preds)
    
    rapid_metrics = {
        "description": "Rapid in-situ WQI estimation without slow 5-day BOD laboratory incubation",
        "features_used": rapid_features,
        "r2_test": round(rapid_r2, 4),
        "mae_test": round(rapid_mae, 4)
    }
    print(f"[Rapid In-Situ Sensing (No BOD)] R2: {rapid_r2:.4f} | MAE: {rapid_mae:.4f}")

    # Generate sample actual vs predicted points for dashboard scatter plot
    test_sample_df = pd.DataFrame({
        'actual_wqi': y_test.values[:100],
        'predicted_wqi': best_model_obj.predict(X_test[:100]),
        'bod': X_test['bod'].values[:100],
        'dissolved_oxygen': X_test['dissolved_oxygen'].values[:100]
    })
    test_sample_records = test_sample_df.round(2).to_dict(orient='records')

    # Save artifacts
    artifacts = {
        "total_training_samples": len(df_clean),
        "features": features,
        "best_model_name": best_model_name,
        "regression_results": results,
        "feature_importance": feature_importance,
        "hotspot_classifier_metrics": clf_metrics,
        "rapid_sensing_model": rapid_metrics,
        "test_sample_predictions": test_sample_records
    }

    with open(METRICS_OUTPUT, "w") as f:
        json.dump(artifacts, f, indent=2)

    print(f"ML artifacts successfully written to: {METRICS_OUTPUT}")

if __name__ == "__main__":
    train_models()
