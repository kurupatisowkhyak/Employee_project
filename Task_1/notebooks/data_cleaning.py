#!/usr/bin/env python
# coding: utf-8

# In[5]:


import pandas as pd
import numpy as np
from pathlib import Path

# =====================================
# 1. LOAD DATASET
# =====================================

df = pd.read_csv("../data/employee_attrition.csv")

print("DATASET LOADED SUCCESSFULLY")
print("Original Shape:", df.shape)

# =====================================
# 2. BEFORE CLEANING SUMMARY
# =====================================

before_rows = len(df)
before_missing = df.isnull().sum().sum()
before_duplicates = df.duplicated().sum()

# =====================================
# 3. FIX DATA TYPES
# =====================================

# Convert numeric columns stored as text
for col in df.select_dtypes(include=["object"]).columns:
    converted = pd.to_numeric(df[col], errors="coerce")

    if df[col].notna().sum() > 0 and (
        converted.notna().sum() == df[col].notna().sum()
    ):
        df[col] = converted

# Convert date columns if present
for col in df.columns:
    if "date" in col.lower():
        df[col] = pd.to_datetime(df[col], errors="coerce")

# =====================================
# 4. HANDLE MISSING VALUES
# =====================================

missing_decisions = []

for col in df.columns:

    missing_count = df[col].isnull().sum()

    if missing_count > 0:

        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].median())
            decision = "Filled with median"

        else:
            mode_value = df[col].mode()

            if not mode_value.empty:
                df[col] = df[col].fillna(mode_value.iloc[0])
                decision = "Filled with mode"
            else:
                df[col] = df[col].fillna("Unknown")
                decision = "Filled with Unknown"

    else:
        decision = "No missing values"

    missing_decisions.append({
        "Column": col,
        "Missing Before": missing_count,
        "Decision": decision
    })

# =====================================
# 5. STANDARDISE TEXT
# =====================================

for col in df.select_dtypes(include=["object", "str"]).columns:
    df[col] = df[col].str.strip().str.title()

# =====================================
# 6. CONVERT CATEGORICAL COLUMNS
# =====================================

categorical_columns = [
    "Department",
    "JobRole",
    "Gender",
    "MaritalStatus",
    "EducationField",
    "BusinessTravel",
    "OverTime",
    "Attrition"
]

for col in categorical_columns:
    if col in df.columns:
        df[col] = df[col].astype("category")

# =====================================
# 7. REMOVE DUPLICATES
# =====================================

df = df.drop_duplicates().copy()

# =====================================
# 8. DETECT OUTLIERS USING IQR
# =====================================

numeric_columns = df.select_dtypes(include=np.number).columns

outlier_results = []

for col in numeric_columns:

    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    count = (
        (df[col] < lower) |
        (df[col] > upper)
    ).sum()

    outlier_results.append({
        "Column": col,
        "Outliers": count,
        "Decision": "Retained for review"
    })

outlier_summary = pd.DataFrame(outlier_results)

# =====================================
# 9. AFTER CLEANING SUMMARY
# =====================================

after_rows = len(df)
after_missing = df.isnull().sum().sum()
after_duplicates = df.duplicated().sum()

summary = pd.DataFrame({
    "Metric": ["Rows", "Missing Values", "Duplicates"],
    "Before": [
        before_rows,
        before_missing,
        before_duplicates
    ],
    "After": [
        after_rows,
        after_missing,
        after_duplicates
    ]
})

# =====================================
# 10. SAVE OUTPUT FILES
# =====================================

Path("../reports").mkdir(exist_ok=True)

df.to_csv("../clean_data.csv", index=False)

summary.to_csv(
    "../reports/cleaning_summary.csv",
    index=False
)

pd.DataFrame(missing_decisions).to_csv(
    "../reports/missing_value_decisions.csv",
    index=False
)

outlier_summary.to_csv(
    "../reports/outlier_summary.csv",
    index=False
)

# =====================================
# 11. DISPLAY FINAL RESULTS
# =====================================

print("\nBEFORE AND AFTER CLEANING")
print(summary.to_string(index=False))

print("\nMISSING VALUE DECISIONS")
print(pd.DataFrame(missing_decisions).to_string(index=False))

print("\nOUTLIER SUMMARY")
print(outlier_summary.to_string(index=False))

print("\nFINAL DATASET SHAPE:", df.shape)
print("Remaining Missing Values:", after_missing)
print("Remaining Duplicates:", after_duplicates)

print("\nDATA CLEANING COMPLETED!")
print("Cleaned dataset saved successfully!")


# In[ ]:




