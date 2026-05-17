import pandas as pd
import numpy as np
import os

def clean_data(filepath):
    
    # ── Load raw data ──────────────────────────────────────
    df = pd.read_csv(filepath)
    print("=" * 45)
    print("     DATA CLEANING REPORT - STEP 2")
    print("=" * 45)
    print(f"  Raw data shape : {df.shape[0]} rows x {df.shape[1]} columns")

    # ── Step 2a: Remove duplicates ─────────────────────────
    before = len(df)
    df.drop_duplicates(inplace=True)
    after = len(df)
    print(f"\n  Duplicates removed : {before - after}")

    # ── Step 2b: Handle missing values ─────────────────────
    print(f"  Null values before : {df.isnull().sum().sum()}")
    
    # Fill missing numbers with median
    for col in df.select_dtypes(include=[np.number]).columns:
        df[col].fillna(df[col].median(), inplace=True)
    
    # Fill missing text with 'Unknown'
    for col in df.select_dtypes(include=['object']).columns:
        df[col].fillna('Unknown', inplace=True)
    
    print(f"  Null values after  : {df.isnull().sum().sum()}")

    # ── Step 2c: Standardize text columns ──────────────────
    # Make all text columns consistent (e.g. 'male' → 'Male')
    text_cols = ['Gender', 'Medical Condition', 'Admission Type', 
                 'Test Results', 'Medication']
    for col in text_cols:
        if col in df.columns:
            df[col] = df[col].str.strip().str.title()

    # ── Step 2d: Fix date columns ──────────────────────────
    df['Date of Admission'] = pd.to_datetime(df['Date of Admission'])
    df['Discharge Date']    = pd.to_datetime(df['Discharge Date'])
    print(f"\n  Date columns converted to datetime format")

    # ── Step 2e: Add useful derived columns ────────────────
    # Length of hospital stay in days
    df['Length of Stay'] = (df['Discharge Date'] - df['Date of Admission']).dt.days
    print(f"  Added column : 'Length of Stay' (days)")

    # Extract admission year and month for trend analysis
    df['Admission Year']  = df['Date of Admission'].dt.year
    df['Admission Month'] = df['Date of Admission'].dt.month
    print(f"  Added columns: 'Admission Year', 'Admission Month'")

    # ── Step 2f: Rename columns (remove spaces) ────────────
    df.columns = df.columns.str.strip().str.replace(' ', '_')
    print(f"\n  Column names standardized (spaces → underscores)")

    # ── Final report ───────────────────────────────────────
    print(f"\n  Clean data shape : {df.shape[0]} rows x {df.shape[1]} columns")
    print("\nColumn names after cleaning:")
    for col in df.columns:
        print(f"  - {col}  [{df[col].dtype}]")

    # ── Save cleaned data ──────────────────────────────────
    output_path = "data/cleaned_healthcare_data.csv"
    df.to_csv(output_path, index=False)
    print(f"\n  Cleaned data saved to : {output_path}")
    print("\n[SUCCESS] Data cleaning complete!")
    print("=" * 45)

    return df

# Run cleaning
df_clean = clean_data("data/healthcare_dataset.csv")