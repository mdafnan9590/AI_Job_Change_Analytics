
import pandas as pd
import joblib

from pathlib import Path
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import (
    OneHotEncoder,
    OrdinalEncoder,
    StandardScaler
)

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data" / "processed"
MODEL_DIR = PROJECT_ROOT / "models"

MODEL_DIR.mkdir(parents=True, exist_ok=True)

# Load training and testing datasets
train_df = pd.read_csv(DATA_DIR / "train_data.csv")
test_df = pd.read_csv(DATA_DIR / "test_data.csv")

# Separate features and target
X_train = train_df.drop(columns=["target"])
y_train = train_df["target"]

X_test = test_df.drop(columns=["target"])
y_test = test_df["target"]

# Feature groups
numerical_features = [
    "city_development_index",
    "training_hours"
]

onehot_features = [
    "city",
    "gender",
    "relevent_experience",
    "enrolled_university",
    "major_discipline",
    "company_type"
]

ordinal_features = [
    "education_level",
    "experience",
    "company_size",
    "last_new_job"
]

# Ordinal category orders

education_order = [
    "Primary School",
    "High School",
    "Graduate",
    "Masters",
    "Phd"
]

experience_order = [
    "<1", "1", "2", "3", "4", "5", "6", "7",
    "8", "9", "10", "11", "12", "13", "14",
    "15", "16", "17", "18", "19", "20", ">20"
]

company_size_order = [
    "<10", "10/49", "50-99", "100-500",
    "500-999", "1000-4999", "5000-9999",
    "10000+"
]

last_new_job_order = [
    "never", "1", "2", "3", "4", ">4"
]

ordinal_categories = [
    education_order,
    experience_order,
    company_size_order,
    last_new_job_order
]

# Create preprocessing transformer
preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), numerical_features),

        ("onehot",
         OneHotEncoder(handle_unknown="ignore"),
         onehot_features),

        ("ordinal",
         OrdinalEncoder(
             categories=ordinal_categories,
             handle_unknown="use_encoded_value",
             unknown_value=-1
         ),
         ordinal_features)
    ]
)

# Fit ONLY on training data
X_train_encoded = preprocessor.fit_transform(X_train)

# Transform testing data using the fitted training preprocessor
X_test_encoded = preprocessor.transform(X_test)

# Convert sparse matrices to dense arrays if necessary
if hasattr(X_train_encoded, "toarray"):
    X_train_encoded = X_train_encoded.toarray()

if hasattr(X_test_encoded, "toarray"):
    X_test_encoded = X_test_encoded.toarray()

# Get transformed feature names
feature_names = preprocessor.get_feature_names_out()

# Create DataFrames
train_encoded_df = pd.DataFrame(
    X_train_encoded,
    columns=feature_names
)

test_encoded_df = pd.DataFrame(
    X_test_encoded,
    columns=feature_names
)

# Save encoded features and targets separately
train_encoded_df["target"] = y_train.reset_index(drop=True)
test_encoded_df["target"] = y_test.reset_index(drop=True)

train_encoded_df.to_csv(
    DATA_DIR / "train_encoded.csv",
    index=False
)

test_encoded_df.to_csv(
    DATA_DIR / "test_encoded.csv",
    index=False
)

# Save fitted preprocessing pipeline
joblib.dump(
    preprocessor,
    MODEL_DIR / "final_preprocessor.pkl"
)

# Display results
print("========== FINAL PREPROCESSING COMPLETED ==========")

print("\nTraining encoded shape:", train_encoded_df.shape)
print("Testing encoded shape:", test_encoded_df.shape)

print("\nTraining target distribution:")
print(train_encoded_df["target"].value_counts())

print("\nTesting target distribution:")
print(test_encoded_df["target"].value_counts())

print("\nTraining encoded data saved successfully!")
print("Testing encoded data saved successfully!")
print("Final preprocessor saved successfully!")

print("\nFeature engineering preprocessing completed!")
