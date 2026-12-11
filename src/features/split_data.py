
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = PROJECT_ROOT / "data" / "processed" / "cleaned_hr_data.csv"
OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(DATA_PATH)

print("Dataset loaded successfully!")
print("Original dataset shape:", df.shape)

# Separate input features and target
X = df.drop(columns=["enrollee_id", "target"])
y = df["target"]

# Split dataset into 80% training and 20% testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Save training and testing datasets
train_df = X_train.copy()
train_df["target"] = y_train

test_df = X_test.copy()
test_df["target"] = y_test

train_path = OUTPUT_DIR / "train_data.csv"
test_path = OUTPUT_DIR / "test_data.csv"

train_df.to_csv(train_path, index=False)
test_df.to_csv(test_path, index=False)

# Display results
print("\n========== TRAIN-TEST SPLIT ==========")

print("Training features shape:", X_train.shape)
print("Testing features shape:", X_test.shape)

print("\nTraining target distribution:")
print(y_train.value_counts())

print("\nTesting target distribution:")
print(y_test.value_counts())

print("\nTraining percentage:", round(len(X_train) / len(df) * 100, 2))
print("Testing percentage:", round(len(X_test) / len(df) * 100, 2))

print("\nTraining data saved:", train_path)
print("Testing data saved:", test_path)

print("\nTrain-test split completed successfully!")
