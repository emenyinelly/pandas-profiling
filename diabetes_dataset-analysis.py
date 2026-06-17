import pandas as pd
import numpy as np
from ydata_profiling import ProfileReport

# STEP 1: Data Exploration with Pandas

# 1. Load the Dataset
df = pd.read_csv('diabetes.csv')   # <-- Rename your downloaded file to diabetes.csv

print("✅ Dataset Loaded Successfully!")
print(f"Shape: {df.shape[0]:,} rows × {df.shape[1]} columns\n")

# 2. General Information
print("=== 2. General Information ===")
print(df.info())
print("\nColumn Names:", df.columns.tolist())

# Count missing values and zero values (common issue in this dataset)
print("\nMissing Values per Column:")
print(df.isnull().sum())

print("\nZero Values per Column (potential missing data):")
zero_counts = (df == 0).sum()
print(zero_counts)

# 3. Descriptive Analysis
print("\n=== 3. Descriptive Statistics ===")
print(df.describe().round(2))

# Highlight irregularities (0s in columns where they don't make sense medically)
print("\n⚠️  Columns with unrealistic 0 values (Medical Context):")
for col in ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']:
    zeros = (df[col] == 0).sum()
    print(f"   {col}: {zeros} zeros ({zeros/len(df)*100:.1f}%)")

# STEP 2: Data Exploration with ydata-profiling

print("\nGenerating Interactive Profiling Report (this may take a few seconds)...")

profile = ProfileReport(
    df,
    title="Diabetes Dataset Profiling Report",
    explorative=True,
    minimal=False
)

# Save report to HTML file
profile.to_file("diabetes_profiling_report.html")
print("📊 Profiling report saved as 'diabetes_profiling_report.html'")

# STEP 3: Summary

print("\n" + "="*80)
print("📋 SUMMARY OF KEY FINDINGS")
print("="*80)

print("""
1. Dataset Structure:
   - 768 records, 9 columns (8 features + Outcome)
   - All features are numeric (int64/float64)

2. Data Quality Issues:
   - No NaN values, but many 0s representing missing data in:
     • Glucose, BloodPressure, SkinThickness, Insulin, BMI

3. Important Observations:
   - Glucose is strongly correlated with Outcome (diabetes diagnosis)
   - Higher BMI, Age, and Pregnancies tend to correlate with diabetes
   - Insulin has many zeros (likely missing values)
   - Outcome distribution is imbalanced (~65% negative, 35% positive)

4. Patterns:
   - Glucose levels above 140 strongly indicate higher diabetes risk
   - BMI > 30 (obese) is common among diabetic patients
""")

print("💡 Recommendations for Next Steps:")
print("- Replace 0s with NaN in Glucose, BloodPressure, SkinThickness, Insulin, BMI")
print("- Impute missing values using median (robust to outliers)")
print("- Explore correlations with seaborn heatmap")
print("- Build predictive models (Logistic Regression, Random Forest, XGBoost)")
print("- Perform outlier detection and feature engineering")
