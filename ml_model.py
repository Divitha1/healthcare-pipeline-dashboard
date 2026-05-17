import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, classification_report,
                             confusion_matrix)
import warnings
warnings.filterwarnings('ignore')

def train_model(filepath):

    # ── Load featured data ─────────────────────────────────
    df = pd.read_csv(filepath)
    print("=" * 45)
    print("      ML MODEL REPORT - STEP 6")
    print("=" * 45)
    print(f"  Input shape : {df.shape[0]} rows x {df.shape[1]} columns")

    # ── Select features and target ─────────────────────────
    features = [
        'Age',
        'Billing_Amount',
        'Length_of_Stay',
        'Risk_Score',
        'Admission_Month',
        'Medical_Condition',
        'Gender',
        'Admission_Type',
        'Age_Group',
        'Risk_Category',
        'Billing_Category'
    ]
    target = 'Readmission_Risk'

    df_model = df[features + [target]].copy()

    # ── Encode categorical columns ─────────────────────────
    le = LabelEncoder()
    categorical_cols = [
        'Medical_Condition', 'Gender', 'Admission_Type',
        'Age_Group', 'Risk_Category', 'Billing_Category'
    ]
    for col in categorical_cols:
        df_model[col] = le.fit_transform(df_model[col].astype(str))

    print(f"\n  Target column    : {target}")
    print(f"  Features used    : {len(features)}")
    print(f"  Readmission cases: {df_model[target].sum()}")
    print(f"  Non-readmission  : {len(df_model) - df_model[target].sum()}")

    # ── Split data ─────────────────────────────────────────
    X = df_model[features]
    y = df_model[target]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    print(f"\n  Training set : {len(X_train)} records")
    print(f"  Testing set  : {len(X_test)} records")

    # ── Model 1: Logistic Regression ───────────────────────
    print("\n" + "=" * 45)
    print("  MODEL 1 : Logistic Regression")
    print("=" * 45)
    lr = LogisticRegression(max_iter=1000, random_state=42)
    lr.fit(X_train, y_train)
    lr_pred = lr.predict(X_test)
    lr_acc  = accuracy_score(y_test, lr_pred)
    print(f"  Accuracy : {lr_acc * 100:.2f}%")
    print("\n  Classification Report:")
    print(classification_report(y_test, lr_pred,
          target_names=['Not Readmitted', 'Readmitted']))

    # ── Model 2: Random Forest ─────────────────────────────
    print("=" * 45)
    print("  MODEL 2 : Random Forest")
    print("=" * 45)
    rf = RandomForestClassifier(n_estimators=100, random_state=42)
    rf.fit(X_train, y_train)
    rf_pred = rf.predict(X_test)
    rf_acc  = accuracy_score(y_test, rf_pred)
    print(f"  Accuracy : {rf_acc * 100:.2f}%")
    print("\n  Classification Report:")
    print(classification_report(y_test, rf_pred,
          target_names=['Not Readmitted', 'Readmitted']))

    # ── Feature Importance (Random Forest) ────────────────
    print("=" * 45)
    print("  FEATURE IMPORTANCE (Random Forest)")
    print("=" * 45)
    importance_df = pd.DataFrame({
        'Feature'   : features,
        'Importance': rf.feature_importances_
    }).sort_values('Importance', ascending=False)
    print(importance_df.to_string(index=False))

    # ── Best model summary ─────────────────────────────────
    print("\n" + "=" * 45)
    print("  SUMMARY")
    print("=" * 45)
    best_model = "Random Forest" if rf_acc > lr_acc else "Logistic Regression"
    best_acc   = max(rf_acc, lr_acc)
    print(f"  Logistic Regression accuracy : {lr_acc * 100:.2f}%")
    print(f"  Random Forest accuracy       : {rf_acc * 100:.2f}%")
    print(f"  Best model                   : {best_model}")
    print(f"  Best accuracy                : {best_acc * 100:.2f}%")

    print("\n[SUCCESS] ML model training complete!")
    print("=" * 45)

    return rf, lr

# Run ML model
rf_model, lr_model = train_model("data/featured_healthcare_data.csv")