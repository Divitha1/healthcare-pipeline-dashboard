import pandas as pd
import sqlite3
import os

def create_database(filepath):
    
    # ── Load featured data ─────────────────────────────────
    df = pd.read_csv(filepath)
    print("=" * 45)
    print("      SQL LAYER REPORT - STEP 4")
    print("=" * 45)
    print(f"  Input shape : {df.shape[0]} rows x {df.shape[1]} columns")

    # ── Create SQLite database ─────────────────────────────
    db_path = "data/healthcare.db"
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    print(f"\n  [+] Database created : {db_path}")

    # ── Load data into database table ──────────────────────
    df.to_sql('patients', conn, if_exists='replace', index=False)
    print(f"  [+] Table created   : patients")
    print(f"  [+] Records loaded  : {len(df)}")

    # ── SQL Query 1: Most common medical conditions ────────
    print("\n" + "=" * 45)
    print("  QUERY 1: Top 5 Medical Conditions")
    print("=" * 45)
    q1 = pd.read_sql_query("""
        SELECT Medical_Condition,
               COUNT(*) as Patient_Count
        FROM patients
        GROUP BY Medical_Condition
        ORDER BY Patient_Count DESC
        LIMIT 5
    """, conn)
    print(q1.to_string(index=False))

    # ── SQL Query 2: Average billing by condition ──────────
    print("\n" + "=" * 45)
    print("  QUERY 2: Average Billing by Condition")
    print("=" * 45)
    q2 = pd.read_sql_query("""
        SELECT Medical_Condition,
               ROUND(AVG(Billing_Amount), 2) as Avg_Billing,
               ROUND(MIN(Billing_Amount), 2) as Min_Billing,
               ROUND(MAX(Billing_Amount), 2) as Max_Billing
        FROM patients
        GROUP BY Medical_Condition
        ORDER BY Avg_Billing DESC
    """, conn)
    print(q2.to_string(index=False))

    # ── SQL Query 3: Patient count by age group ────────────
    print("\n" + "=" * 45)
    print("  QUERY 3: Patient Count by Age Group")
    print("=" * 45)
    q3 = pd.read_sql_query("""
        SELECT Age_Group,
               COUNT(*) as Total_Patients,
               ROUND(AVG(Billing_Amount), 2) as Avg_Billing
        FROM patients
        GROUP BY Age_Group
        ORDER BY Total_Patients DESC
    """, conn)
    print(q3.to_string(index=False))

    # ── SQL Query 4: High risk patients by condition ───────
    print("\n" + "=" * 45)
    print("  QUERY 4: High Risk Patients by Condition")
    print("=" * 45)
    q4 = pd.read_sql_query("""
        SELECT Medical_Condition,
               COUNT(*) as High_Risk_Count
        FROM patients
        WHERE Risk_Category = 'High Risk'
        GROUP BY Medical_Condition
        ORDER BY High_Risk_Count DESC
    """, conn)
    print(q4.to_string(index=False))

    # ── SQL Query 5: Monthly admission trends ─────────────
    print("\n" + "=" * 45)
    print("  QUERY 5: Admissions by Season")
    print("=" * 45)
    q5 = pd.read_sql_query("""
        SELECT Admission_Season,
               COUNT(*) as Total_Admissions,
               ROUND(AVG(Length_of_Stay), 1) as Avg_Stay_Days
        FROM patients
        GROUP BY Admission_Season
        ORDER BY Total_Admissions DESC
    """, conn)
    print(q5.to_string(index=False))

    # ── SQL Query 6: Hospital performance ─────────────────
    print("\n" + "=" * 45)
    print("  QUERY 6: Top 5 Hospitals by Patient Volume")
    print("=" * 45)
    q6 = pd.read_sql_query("""
        SELECT Hospital,
               COUNT(*) as Total_Patients,
               ROUND(AVG(Billing_Amount), 2) as Avg_Billing,
               ROUND(AVG(Length_of_Stay), 1) as Avg_Stay
        FROM patients
        GROUP BY Hospital
        ORDER BY Total_Patients DESC
        LIMIT 5
    """, conn)
    print(q6.to_string(index=False))

    # ── Save queries to SQL file ───────────────────────────
    sql_script = """
-- Healthcare Database SQL Queries
-- Step 4: SQL Layer

-- Query 1: Top 5 Medical Conditions
SELECT Medical_Condition, COUNT(*) as Patient_Count
FROM patients
GROUP BY Medical_Condition
ORDER BY Patient_Count DESC
LIMIT 5;

-- Query 2: Average Billing by Condition
SELECT Medical_Condition,
       ROUND(AVG(Billing_Amount), 2) as Avg_Billing
FROM patients
GROUP BY Medical_Condition
ORDER BY Avg_Billing DESC;

-- Query 3: Patient Count by Age Group
SELECT Age_Group, COUNT(*) as Total_Patients
FROM patients
GROUP BY Age_Group
ORDER BY Total_Patients DESC;

-- Query 4: High Risk Patients
SELECT Medical_Condition, COUNT(*) as High_Risk_Count
FROM patients
WHERE Risk_Category = 'High Risk'
GROUP BY Medical_Condition
ORDER BY High_Risk_Count DESC;

-- Query 5: Admissions by Season
SELECT Admission_Season, COUNT(*) as Total_Admissions
FROM patients
GROUP BY Admission_Season
ORDER BY Total_Admissions DESC;

-- Query 6: Hospital Performance
SELECT Hospital, COUNT(*) as Total_Patients,
       ROUND(AVG(Billing_Amount), 2) as Avg_Billing
FROM patients
GROUP BY Hospital
ORDER BY Total_Patients DESC
LIMIT 5;
"""
    with open("data/queries.sql", "w") as f:
        f.write(sql_script)
    print("\n  [+] SQL script saved : data/queries.sql")

    conn.close()
    print("\n[SUCCESS] SQL layer complete!")
    print("=" * 45)

    return conn

# Run SQL layer
create_database("data/featured_healthcare_data.csv")