
import pandas as pd
from pathlib import Path

# Load cleaned dataset
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "cleaned_hr_data.csv"
)

df = pd.read_csv(DATA_PATH)

# Categorical columns
categorical_columns = [
    "city",
    "gender",
    "relevent_experience",
    "enrolled_university",
    "education_level",
    "major_discipline",
    "experience",
    "company_size",
    "company_type",
    "last_new_job"
]

print("========== DATA TYPES ==========")
print(df.dtypes)

print("\n========== UNKNOWN VALUE COUNTS ==========")

for column in categorical_columns:
    unknown_count = (df[column] == "Unknown").sum()
    print(f"{column}: {unknown_count}")

print("\n========== CATEGORY VALUES ==========")

for column in categorical_columns:
    print(f"\n{column}")
    print(df[column].value_counts())

print("\n========== IMPORTANT CATEGORY CHECKS ==========")

print("Experience categories:")
print(sorted(df["experience"].unique()))

print("\nCompany size categories:")
print(sorted(df["company_size"].unique()))

print("\nLast new job categories:")
print(sorted(df["last_new_job"].unique()))

print("\nCategorical validation completed!")
