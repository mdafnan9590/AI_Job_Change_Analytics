
import pandas as pd
from pathlib import Path

# Get the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Define the dataset location
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "aug_train.csv"

# Check whether the dataset exists
if not DATA_PATH.exists():
    raise FileNotFoundError(
        f"Dataset not found: {DATA_PATH}\n"
        "Please place aug_train.csv inside data/raw/"
    )

# Load the dataset
df = pd.read_csv(DATA_PATH)

# 1. Display first five records
print("\n========== FIRST 5 ROWS ==========")
print(df.head())

# 2. Display dataset dimensions
print("\n========== DATASET SHAPE ==========")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 3. Display column names
print("\n========== COLUMN NAMES ==========")
print(df.columns.tolist())

# 4. Display data types
print("\n========== DATA TYPES ==========")
print(df.dtypes)

# 5. Display missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# 6. Display duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print(df.duplicated().sum())

# 7. Display target distribution
print("\n========== TARGET DISTRIBUTION ==========")
print(df["target"].value_counts(dropna=False))

# 8. Display basic numerical statistics
print("\n========== NUMERICAL SUMMARY ==========")
print(df.describe())
