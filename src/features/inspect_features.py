
import pandas as pd
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "data" / "processed" / "cleaned_hr_data.csv"

# Load cleaned dataset
df = pd.read_csv(DATA_PATH)

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)

# Separate identifier, input features and target
identifier = "enrollee_id"
target = "target"

X = df.drop(columns=[identifier, target])
y = df[target]

print("\n========== FEATURE INFORMATION ==========")

print("\nIdentifier column:")
print(identifier)

print("\nInput features (X):")
print(X.columns.tolist())

print("\nTotal input features:", X.shape[1])

print("\nTarget variable (y):")
print(target)

print("\nTarget shape:", y.shape)

print("\n========== FEATURE DATA TYPES ==========")
print(X.dtypes)

print("\n========== TARGET DISTRIBUTION ==========")
print(y.value_counts())

print("\nFeature inspection completed!")
