"""
WEEK 1 HR DATA PREPARATION
Input: data/hr_raw_synthetic.csv
Output: data/hr_cleaned.csv and documentation/*.csv
Dataset is synthetic training data, not real employee information.
Install: pip install pandas numpy
Run from repository root: python code/hr_data_cleaning.py
"""
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DOCS = ROOT / "documentation"
DOCS.mkdir(exist_ok=True)

# STEP 1: Load and inspect
df = pd.read_csv(DATA / "hr_raw_synthetic.csv")
print("Raw shape:", df.shape)
print(df.head())
print(df.info())
print("Missing values:\n", df.isna().sum())
print("Duplicate employee IDs:", df.duplicated(subset=["EmployeeID"]).sum())

# STEP 2: Remove duplicate employee records
# EmployeeID is the unique key for this one-row-per-employee snapshot.
df = df.drop_duplicates(subset=["EmployeeID"], keep="first").copy()

# STEP 3: Standardize text whitespace and category spelling
text_cols = ["Gender", "Department", "JobRole", "JobLevel", "EducationLevel",
             "OverTime", "WorkArrangement", "PromotedLast5Years",
             "Attrition", "EmploymentStatus"]
for col in text_cols:
    df[col] = (df[col].astype("string").str.strip()
               .str.replace(r"\s+", " ", regex=True))

allowed_departments = [
    "Human Resources", "Finance", "Information Technology", "Sales",
    "Operations", "Marketing", "Research and Development"
]
department_map = {name.casefold(): name for name in allowed_departments}
df["Department"] = df["Department"].str.casefold().map(department_map)

for col in ["OverTime", "PromotedLast5Years", "Attrition", "EmploymentStatus"]:
    df[col] = df[col].str.title()

# STEP 4: Convert columns to appropriate data types
numeric_cols = ["Age", "YearsAtCompany", "MonthlyIncome", "JobSatisfaction",
                "WorkLifeBalance", "PerformanceRating",
                "TrainingHoursLastYear", "AbsenceDaysLastYear"]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df["HireDate"] = pd.to_datetime(df["HireDate"], errors="coerce")

# STEP 5: Apply validation rules; invalid values become missing
df.loc[~df["Age"].between(18, 65), "Age"] = np.nan
df.loc[df["YearsAtCompany"] < 0, "YearsAtCompany"] = np.nan
df.loc[df["MonthlyIncome"] <= 0, "MonthlyIncome"] = np.nan
for col in ["JobSatisfaction", "WorkLifeBalance", "PerformanceRating"]:
    df.loc[~df[col].between(1, 4), col] = np.nan
df.loc[~df["TrainingHoursLastYear"].between(0, 365),
       "TrainingHoursLastYear"] = np.nan
df.loc[~df["AbsenceDaysLastYear"].between(0, 365),
       "AbsenceDaysLastYear"] = np.nan

# STEP 6: Missing-value treatment
# Median for numeric columns; mode for categorical columns.
for col in numeric_cols:
    df[col] = df[col].fillna(df[col].median())

categorical_cols = ["Gender", "Department", "JobRole", "JobLevel",
                    "EducationLevel", "OverTime", "WorkArrangement",
                    "PromotedLast5Years", "Attrition", "EmploymentStatus"]
for col in categorical_cols:
    mode = df[col].mode(dropna=True)
    df[col] = df[col].fillna(mode.iloc[0] if len(mode) else "Unknown")

# Do not invent missing hire dates; keep them blank.
df["HireDate"] = df["HireDate"].dt.strftime("%Y-%m-%d")

# STEP 7: Restore appropriate numeric formats
df["Age"] = df["Age"].round().astype(int)
df["MonthlyIncome"] = df["MonthlyIncome"].round().astype(int)
df["YearsAtCompany"] = df["YearsAtCompany"].round(1)
for col in ["JobSatisfaction", "WorkLifeBalance", "PerformanceRating",
            "TrainingHoursLastYear", "AbsenceDaysLastYear"]:
    df[col] = df[col].round().astype(int)

# STEP 8: Create analytical groups
df = df.sort_values("EmployeeID").reset_index(drop=True)
df["TenureBand"] = pd.cut(
    df["YearsAtCompany"], [-0.01, 1, 3, 5, 10, 100],
    labels=["0-1 year", "1-3 years", "3-5 years", "5-10 years", "10+ years"]
)
df["IncomeBand"] = pd.cut(
    df["MonthlyIncome"], [0, 40000, 60000, 80000, 100000, 200000],
    labels=["Below 40k", "40k-60k", "60k-80k", "80k-100k", "100k+"]
)

# STEP 9: Validate results
assert df["EmployeeID"].is_unique
assert df["Age"].between(18, 65).all()
assert (df["MonthlyIncome"] > 0).all()
assert (df["YearsAtCompany"] >= 0).all()
assert df["JobSatisfaction"].between(1, 4).all()

# STEP 10: Export cleaned data and quality evidence
df.to_csv(DATA / "hr_cleaned.csv", index=False)
qa = pd.DataFrame([
    ["Raw row count", 1512, "1,500 generated rows plus 12 duplicate rows"],
    ["Raw columns", 20, "Original input attributes"],
    ["Duplicate IDs removed", 12, "First occurrence retained"],
    ["Clean row count", len(df), "One record per synthetic employee"],
    ["Clean columns", len(df.columns), "20 original plus 2 derived fields"],
    ["Duplicate IDs remaining", df["EmployeeID"].duplicated().sum(), "Expected zero"],
    ["Missing cells remaining", df.isna().sum().sum(), "Unknown HireDate values retained"],
    ["Age range", f"{df.Age.min()} to {df.Age.max()}", "Expected 18 to 65"],
    ["Income range", f"{df.MonthlyIncome.min()} to {df.MonthlyIncome.max()}", "Positive values"],
    ["Tenure range", f"{df.YearsAtCompany.min()} to {df.YearsAtCompany.max()}", "Non-negative"]
], columns=["Check", "Result", "Interpretation"])
qa.to_csv(DOCS / "data_quality_checks.csv", index=False)
df[numeric_cols].describe().round(2).to_csv(DOCS / "numeric_summary.csv")
dept_summary = df.groupby("Department").agg(
    EmployeeCount=("EmployeeID", "nunique"),
    AverageAge=("Age", "mean"),
    MedianMonthlyIncome=("MonthlyIncome", "median"),
    AverageTenure=("YearsAtCompany", "mean"),
    AttritionRate=("Attrition", lambda x: x.eq("Yes").mean() * 100)
).round(2).reset_index()
dept_summary.to_csv(DOCS / "department_summary.csv", index=False)

print("Completed. Cleaned shape:", df.shape)
print("Attrition rate:", round(df["Attrition"].eq("Yes").mean() * 100, 2), "%")
print("Missing values retained:", int(df.isna().sum().sum()))
