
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
