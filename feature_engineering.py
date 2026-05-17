import pandas as pd
import numpy as np

def engineer_features(filepath):
    
    # ── Load cleaned data ──────────────────────────────────
    df = pd.read_csv(filepath)
    print("=" * 45)
    print("   FEATURE ENGINEERING REPORT - STEP 3")
    print("=" * 45)
    print(f"  Input shape : {df.shape[0]} rows x {df.shape[1]} columns")

    # ── Feature 1: Age Groups ──────────────────────────────
    def categorize_age(age):
        if age <= 18:
            return 'Child'
        elif age <= 40:
            return 'Young Adult'
        elif age <= 60:
            return 'Middle Age'
        else:
            return 'Senior'
    
    df['Age_Group'] = df['Age'].apply(categorize_age)
    print("\n  [+] Feature added : Age_Group")
    print(f"      {df['Age_Group'].value_counts().to_dict()}")

    # ── Feature 2: Risk Score ──────────────────────────────
    # Higher age + serious condition = higher risk
    risk_conditions = {
        'Cancer': 5,
        'Heart Disease': 5,
        'Diabetes': 4,
        'Hypertension': 3,
        'Obesity': 3,
        'Asthma': 2,
        'Arthritis': 2
    }
    
    def calculate_risk(row):
        condition_score = risk_conditions.get(row['Medical_Condition'], 1)
        age_score = 1 if row['Age'] <= 40 else (2 if row['Age'] <= 60 else 3)
        return condition_score + age_score
    
    df['Risk_Score'] = df.apply(calculate_risk, axis=1)
    print("\n  [+] Feature added : Risk_Score")
    print(f"      Min: {df['Risk_Score'].min()}  "
          f"Max: {df['Risk_Score'].max()}  "
          f"Avg: {df['Risk_Score'].mean():.1f}")

    # ── Feature 3: Risk Category ───────────────────────────
    def risk_category(score):
        if score <= 3:
            return 'Low Risk'
        elif score <= 5:
            return 'Medium Risk'
        else:
            return 'High Risk'
    
    df['Risk_Category'] = df['Risk_Score'].apply(risk_category)
    print("\n  [+] Feature added : Risk_Category")
    print(f"      {df['Risk_Category'].value_counts().to_dict()}")

    # ── Feature 4: Billing Category ───────────────────────
    billing_33 = df['Billing_Amount'].quantile(0.33)
    billing_66 = df['Billing_Amount'].quantile(0.66)
    
    def billing_category(amount):
        if amount <= billing_33:
            return 'Low'
        elif amount <= billing_66:
            return 'Medium'
        else:
            return 'High'
    
    df['Billing_Category'] = df['Billing_Amount'].apply(billing_category)
    print("\n  [+] Feature added : Billing_Category")
    print(f"      {df['Billing_Category'].value_counts().to_dict()}")

    # ── Feature 5: Length of Stay Category ────────────────
    def stay_category(days):
        if days <= 3:
            return 'Short Stay'
        elif days <= 7:
            return 'Medium Stay'
        else:
            return 'Long Stay'
    
    df['Stay_Category'] = df['Length_of_Stay'].apply(stay_category)
    print("\n  [+] Feature added : Stay_Category")
    print(f"      {df['Stay_Category'].value_counts().to_dict()}")

    # ── Feature 6: Readmission Flag (for ML model) ────────
    # If test result is Abnormal = likely readmission risk
    df['Readmission_Risk'] = df['Test_Results'].apply(
        lambda x: 1 if x == 'Abnormal' else 0
    )
    print("\n  [+] Feature added : Readmission_Risk (0=No, 1=Yes)")
    print(f"      At risk: {df['Readmission_Risk'].sum()} patients")

    # ── Feature 7: Season of Admission ────────────────────
    def get_season(month):
        if month in [12, 1, 2]:
            return 'Winter'
        elif month in [3, 4, 5]:
            return 'Spring'
        elif month in [6, 7, 8]:
            return 'Summer'
        else:
            return 'Autumn'
    
    df['Admission_Season'] = df['Admission_Month'].apply(get_season)
    print("\n  [+] Feature added : Admission_Season")
    print(f"      {df['Admission_Season'].value_counts().to_dict()}")

    # ── Final Summary ──────────────────────────────────────
    print(f"\n  Output shape : {df.shape[0]} rows x {df.shape[1]} columns")
    print(f"  New features added : 7")

    # ── Save final dataset ─────────────────────────────────
    output_path = "data/featured_healthcare_data.csv"
    df.to_csv(output_path, index=False)
    print(f"\n  Final dataset saved to : {output_path}")
    print("\n[SUCCESS] Feature engineering complete!")
    print("=" * 45)

    return df

# Run feature engineering
df_featured = engineer_features("data/cleaned_healthcare_data.csv")