
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "data" / "processed" / "cleaned_hr_data.csv"

df = pd.read_csv(DATA_PATH)

# Numerical features
numerical_features = [
    "city_development_index",
    "training_hours"
]

# Nominal categorical features
onehot_features = [
    "city",
    "gender",
    "relevent_experience",
    "enrolled_university",
    "major_discipline",
    "company_type"
]

# Ordered categorical features
ordinal_features = [
    "education_level",
    "experience",
    "company_size",
    "last_new_job"
]

print("========== FEATURE GROUPS ==========")

print("\nNumerical features:")
for col in numerical_features:
    print(col)

print("\nOne-Hot Encoding features:")
for col in onehot_features:
    print(col)

print("\nOrdinal Encoding features:")
for col in ordinal_features:
    print(col)

print("\n========== FEATURE COUNT ==========")
print("Numerical:", len(numerical_features))
print("One-Hot:", len(onehot_features))
print("Ordinal:", len(ordinal_features))
print("Total:", len(numerical_features) + len(onehot_features) + len(ordinal_features))

print("\nFeature grouping completed!")
