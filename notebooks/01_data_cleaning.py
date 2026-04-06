# 01_data_cleaning.py
# Customer Churn Analysis — Step 1: Data Cleaning
# Following the data-cleaning skill workflow

import pandas as pd
import os

# ── Paths ────────────────────────────────────────────────────────────────────
RAW_PATH   = 'data/raw/telco_churn.csv'
CLEAN_PATH = 'data/clean/telco_clean.csv'
os.makedirs('data/clean', exist_ok=True)
os.makedirs('outputs',    exist_ok=True)

# ── Step 1: Load and inspect ─────────────────────────────────────────────────
print("=" * 55)
print("STEP 1 — Load and inspect")
print("=" * 55)

df = pd.read_csv(RAW_PATH)

print(f"Shape:   {df.shape[0]:,} rows × {df.shape[1]} columns")
print(f"\nColumn types:\n{df.dtypes}")
print(f"\nFirst 5 rows:\n{df.head()}")
print(f"\nMissing values:\n{df.isnull().sum()}")
print(f"\nBasic stats:\n{df.describe()}")

# ── Step 2: Flag and remove PII ──────────────────────────────────────────────
print("\n" + "=" * 55)
print("STEP 2 — Flag and remove PII")
print("=" * 55)

pii_cols = ['Customer ID', 'Latitude', 'Longitude', 'Zip Code', 'City', 'State', 'Country']
print(f"PII columns detected: {pii_cols}")
print("Action: dropping before any analysis (per safety rules in CLAUDE.md)")

df = df.drop(columns=pii_cols)
print(f"Shape after PII removal: {df.shape}")

# ── Step 3: Fix data types ───────────────────────────────────────────────────
print("\n" + "=" * 55)
print("STEP 3 — Fix data types")
print("=" * 55)

# TotalCharges loads as string due to whitespace in empty rows
print("Fixing TotalCharges — converting from string to numeric...")
df['Total Charges'] = pd.to_numeric(df['Total Charges'], errors='coerce')
print(f"  Total Charges dtype: {df['Total Charges'].dtype}")

# Convert target variable to binary integer
df['Churn'] = df['Churn Label'].map({'Yes': 1, 'No': 0})
df = df.drop(columns=['Churn Label'])
print(f"  Churn value counts:\n{df['Churn'].value_counts()}")

# Convert remaining Yes/No binary columns
binary_cols = [
    'Married', 'Dependents', 'Phone Service',
    'Paperless Billing', 'Multiple Lines'
]
print(f"\nConverting binary Yes/No columns: {binary_cols}")
for col in binary_cols:
    if col in df.columns:
        df[col] = df[col].map({'Yes': 1, 'No': 0, 'No phone service': 0})

# Convert SeniorCitizen — already 0/1 but confirm
print(f"Senior Citizen dtype: {df['Senior Citizen'].dtype} (already numeric — ok)")

print(f"\nDtypes after conversion:\n{df.dtypes}")

# ── Step 4: Handle missing values ────────────────────────────────────────────
print("\n" + "=" * 55)
print("STEP 4 — Handle missing values")
print("=" * 55)

missing = df.isnull().sum()
missing = missing[missing > 0]
print(f"Columns with missing values:\n{missing}")

# TotalCharges: fill with median
# Reason: median is robust to outliers vs mean; only 11 rows affected (~0.2%)
missing_pct = df['Total Charges'].isnull().mean() * 100
print(f"\nTotalCharges missing: {df['Total Charges'].isnull().sum()} rows ({missing_pct:.1f}%)")
print("Action: filling with median (< 1% missing, robust to outliers)")
median_val = df['Total Charges'].median()
df['Total Charges'] = df['Total Charges'].fillna(median_val)
print(f"  Median used: ${median_val:.2f}")

# Re-check
remaining_missing = df.isnull().sum().sum()
print(f"\nTotal missing values remaining: {remaining_missing}")

# ── Step 5: Validate and save ────────────────────────────────────────────────
print("\n" + "=" * 55)
print("STEP 5 — Validate and save")
print("=" * 55)

print(f"Final shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
print(f"\nChurn distribution:")
churn_dist = df['Churn'].value_counts(normalize=True)
print(f"  No churn : {churn_dist[0]:.1%}")
print(f"  Churned  : {churn_dist[1]:.1%}")

print(f"\nSample of clean data:\n{df.head()}")

df.to_csv(CLEAN_PATH, index=False)
print(f"\nSaved: {CLEAN_PATH}")

# ── Checklist ────────────────────────────────────────────────────────────────
print("\n" + "=" * 55)
print("CLEANING CHECKLIST")
print("=" * 55)
checks = {
    "No PII columns":              'customerID' not in df.columns,
    "No unexpected missing values": df[['Total Charges', 'Churn', 'Monthly Charge']].isnull().sum().sum() == 0,
    "Churn is binary int":         df['Churn'].dtype in ['int64','int32'],
    "Total Charges is numeric":     pd.api.types.is_numeric_dtype(df['Total Charges']),
    "Clean file saved":            os.path.exists(CLEAN_PATH),
}
all_passed = True
for check, passed in checks.items():
    status = "PASS" if passed else "FAIL"
    print(f"  [{status}] {check}")
    if not passed:
        all_passed = False

print("\n" + ("All checks passed. Ready for analysis." if all_passed else "Fix failing checks before proceeding."))
