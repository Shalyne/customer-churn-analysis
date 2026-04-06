---
name: data-cleaning
description: Use this skill whenever the user wants to clean, validate, or prepare a dataset for analysis. Triggers include: "clean this data", "prepare the dataset", "fix missing values", "handle nulls", "check data quality", "get the data ready", or any request to process a raw CSV or dataframe before analysis. Also use when the user uploads a dataset and asks what to do next. Always use this skill at the start of any new dataset — don't just dive into analysis without cleaning first.
---

# Data cleaning skill

A reusable workflow for cleaning raw datasets before analysis. Follows safe, documented practices suitable for a portfolio project.

## Step 1 — Load and inspect

Always start here. Never skip.

```python
import pandas as pd

df = pd.read_csv('data/raw/your_file.csv')

print("Shape:", df.shape)
print("\nColumn types:\n", df.dtypes)
print("\nFirst 5 rows:\n", df.head())
print("\nMissing values:\n", df.isnull().sum())
print("\nBasic stats:\n", df.describe())
```

Flag any column that looks like PII (names, IDs, emails, phone numbers) before proceeding. For this project, `customerID` must be masked or dropped.

## Step 2 — Handle PII

```python
# Drop or mask identifier columns before any analysis
df = df.drop(columns=['customerID'])
# If you need to keep an ID for joining later, hash it instead:
# df['customerID'] = df['customerID'].apply(lambda x: hash(x))
```

## Step 3 — Fix data types

Check and convert columns to the right types. Common issues in the Telco dataset:

```python
# TotalCharges is sometimes loaded as string due to spaces — fix it
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')

# Convert target variable to binary integer
df['Churn'] = df['Churn'].map({'Yes': 1, 'No': 0})

# Convert binary yes/no columns
binary_cols = ['Partner', 'Dependents', 'PhoneService', 'PaperlessBilling']
for col in binary_cols:
    df[col] = df[col].map({'Yes': 1, 'No': 0})
```

## Step 4 — Handle missing values

```python
# Check what's missing after type conversion
print("Missing after conversion:\n", df.isnull().sum())

# For numeric columns — fill with median (robust to outliers)
df['TotalCharges'] = df['TotalCharges'].fillna(df['TotalCharges'].median())

# For categorical columns — fill with mode or 'Unknown'
# df['SomeColumn'] = df['SomeColumn'].fillna(df['SomeColumn'].mode()[0])
```

Document every decision. Write a comment explaining *why* you chose median vs mode vs drop.

## Step 5 — Validate and save

```python
# Final checks
print("Final shape:", df.shape)
print("Missing values remaining:\n", df.isnull().sum())
print("Churn distribution:\n", df['Churn'].value_counts(normalize=True))

# Save cleaned file — never overwrite raw data
df.to_csv('data/clean/telco_clean.csv', index=False)
print("Saved to data/clean/telco_clean.csv")
```

## Output checklist

Before calling data "clean", verify:
- [ ] No PII columns remain
- [ ] No unexpected nulls
- [ ] All numeric columns are numeric type
- [ ] Target column is binary integer (0/1)
- [ ] Cleaned file saved to /data/clean, raw file untouched
- [ ] Shape and dtypes printed and confirmed

## Notes for this project

- Raw file lives in `/data/raw/` — never modify it
- Always save cleaned output to `/data/clean/`
- Print shape and head after every transformation step
- If a column has more than 20% missing values, flag it to the user before deciding to drop or fill
