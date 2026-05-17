import pandas as pd
import os
def load_data(filepath):
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    
    df = pd.read_csv(filepath)
    
    print("=" * 45)
    print("     INGESTION REPORT - STEP 1")
    print("=" * 45)
    print(f"  File        : {filepath}")
    print(f"  Rows        : {df.shape[0]}")
    print(f"  Columns     : {df.shape[1]}")
    print(f"  Memory      : {df.memory_usage(deep=True).sum() / 1024:.1f} KB")
    print(f"  Null values : {df.isnull().sum().sum()}")
    print("=" * 45)
    print("\nColumn names:")
    for col in df.columns:
        print(f"  - {col}  [{df[col].dtype}]")
    print("\nFirst 3 rows preview:")
    print(df.head(3).to_string())
    print("\n[SUCCESS] Data loaded into df variable.")
    
    return df

df = load_data("data/healthcare_dataset.csv")