
import pandas as pd
from pathlib import Path

# ==========================================
# 1. PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_PATH = PROJECT_ROOT / "data" / "raw" / "aug_train.csv"

OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"
OUTPUT_PATH = OUTPUT_DIR / "cleaned_hr_data.csv"

# ==========================================
# 2. LOAD ORIGINAL DATA
# ==========================================

df = pd.read_csv(RAW_PATH)

print("Original dataset shape:", df.shape)

# ==========================================
# 3. CHECK DUPLICATES
# ==========================================

duplicate_rows = df.duplicated().sum()
duplicate_ids = df["enrollee_id"].duplicated().sum()

print("\nDuplicate rows:", duplicate_rows)
print("Duplicate candidate IDs:", duplicate_ids)

# Remove exact duplicate rows if present
df = df.drop_duplicates()

# Candidate IDs should be unique
if df["enrollee_id"].duplicated().any():
    raise ValueError("Duplicate candidate IDs found. Investigate before continuing.")

# ==========================================
# 4. HANDLE MISSING VALUES
# ==========================================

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

for column in categorical_columns:
    df[column] = df[column].fillna("Unknown")

print("\nMissing values handled.")

# ==========================================
# 5. VALIDATE TARGET VARIABLE
# ==========================================

valid_targets = {0, 1}

if df["target"].isna().any():
    raise ValueError("Target column contains missing values.")

if not set(df["target"].unique()).issubset(valid_targets):
    raise ValueError("Invalid target values found.")

df["target"] = df["target"].astype("int64")

print("Target validation successful.")

# ==========================================
# 6. VALIDATE DATA TYPES
# ==========================================

df["enrollee_id"] = df["enrollee_id"].astype("int64")
df["city_development_index"] = pd.to_numeric(
    df["city_development_index"], errors="raise"
)
df["training_hours"] = pd.to_numeric(
    df["training_hours"], errors="raise"
)

# ==========================================
# 7. CHECK REMAINING MISSING VALUES
# ==========================================

print("\n========== MISSING VALUES AFTER CLEANING ==========")
print(df.isnull().sum())

# ==========================================
# 8. CHECK FINAL DATASET
# ==========================================

print("\n========== FINAL DATASET ==========")
print("Shape:", df.shape)

print("\nTarget distribution:")
print(df["target"].value_counts())

print("\nDuplicate rows:", df.duplicated().sum())

# ==========================================
# 9. SAVE CLEANED DATASET
# ==========================================

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df.to_csv(OUTPUT_PATH, index=False)

print("\nCleaned dataset saved successfully!")
print("Saved location:", OUTPUT_PATH)
