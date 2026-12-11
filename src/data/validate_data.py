
import pandas as pd
from pathlib import Path

# 1. Locate and load cleaned dataset
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "data" / "processed" / "cleaned_hr_data.csv"

df = pd.read_csv(DATA_PATH)

print("Dataset loaded successfully!")
print("Shape:", df.shape)

# 2. Check numerical columns
numeric_columns = [
    "city_development_index",
    "training_hours"
]

print("\n========== NUMERICAL SUMMARY ==========")
print(df[numeric_columns].describe())

# 3. Validate numerical ranges
print("\n========== RANGE VALIDATION ==========")

print(
    "City development index outside 0 to 1:",
    ((df["city_development_index"] < 0) |
     (df["city_development_index"] > 1)).sum()
)

print(
    "Training hours less than or equal to 0:",
    (df["training_hours"] <= 0).sum()
)

# 4. Detect outliers using IQR
print("\n========== OUTLIER CHECK (IQR) ==========")

for column in numeric_columns:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print(f"\nColumn: {column}")
    print("Lower limit:", lower_limit)
    print("Upper limit:", upper_limit)
    print("Outlier count:", len(outliers))

# 5. Final missing-value check
print("\n========== FINAL DATA QUALITY ==========")
print("Total missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())

print("\nValidation completed!")
