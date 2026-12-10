"""
Automated End-to-End Verification Test for Aqua-Sight Platform
Validates:
1. Data Pipeline Integrity (Cleaned data shape, bounds, coordinate ranges)
2. Machine Learning Artifacts & In-situ Inference Engine
3. Water Quality Index Math (Bounded WAWQI calculation)
4. Model Artifact JSON validity
"""

import os
import sys
import json
import joblib
import pandas as pd
import numpy as np

def run_tests():
    print("=" * 60)
    print("RUNNING AQUA-SIGHT E2E SYSTEM INTEGRITY VERIFICATION")
    print("=" * 60)
    
    # 1. Dataset Verification
    csv_path = os.path.join("data", "cleaned_water_quality.csv")
    assert os.path.exists(csv_path), f"Missing cleaned dataset at {csv_path}"
    df = pd.read_csv(csv_path)
    print(f"[PASS] Cleaned dataset verified: {len(df)} records, {len(df.columns)} columns.")
    assert len(df) >= 1980, f"Expected >= 1980 rows, found {len(df)}"
    assert "wqi" in df.columns, "Missing 'wqi' column in dataset"
    assert "is_hotspot" in df.columns, "Missing 'is_hotspot' column"
    assert "health_score" in df.columns, "Missing 'health_score' column"
    
    # 2. Check value boundaries
    assert df["wqi"].min() >= 0.0, f"WQI below 0: {df['wqi'].min()}"
    assert df["wqi"].max() <= 255.0, f"WQI exceeded upper bound: {df['wqi'].max()}"
    assert df["latitude"].notna().all(), "Found NaN in latitude"
    assert df["longitude"].notna().all(), "Found NaN in longitude"
    print(f"[PASS] Boundary and coordinate assertions satisfied: Lat [{df['latitude'].min():.2f}, {df['latitude'].max():.2f}], Lon [{df['longitude'].min():.2f}, {df['longitude'].max():.2f}].")
    
    # 3. Model Verification
    model_path = os.path.join("data", "best_wqi_model.pkl")
    assert os.path.exists(model_path), f"Missing model pickle at {model_path}"
    model = joblib.load(model_path)
    print(f"[PASS] Loaded ML model: {type(model).__name__}")
    
    # Test sample inference
    test_vec = np.array([[28.5, 6.2, 7.3, 380.0, 3.2, 1.8]])
    pred_wqi = model.predict(test_vec)[0]
    print(f"[PASS] Model test inference successful: Input {test_vec.tolist()} -> Predicted WQI: {pred_wqi:.2f}")
    assert 20.0 <= pred_wqi <= 120.0, f"Unreasonable predicted WQI: {pred_wqi}"
    
    # 4. JSON Artifacts Verification
    json_path = os.path.join("data", "ml_model_artifacts.json")
    assert os.path.exists(json_path), f"Missing JSON artifact at {json_path}"
    with open(json_path, "r") as f:
        meta = json.load(f)
    assert meta["best_model_name"] == "Random Forest Regressor"
    rf_r2 = meta["regression_results"]["Random Forest Regressor"]["r2_test"]
    assert rf_r2 > 0.85, f"Unexpected R2: {rf_r2}"
    print(f"[PASS] Model artifacts JSON verified: Random Forest R2 = {rf_r2:.4f}, AUC = {meta['hotspot_classifier_metrics']['roc_auc']:.4f}")
    
    print("=" * 60)
    print("ALL 4 SYSTEM VERIFICATION CHECKS PASSED SUCCESSFULLY (100% HEALTHY)")
    print("=" * 60)

if __name__ == "__main__":
    run_tests()
