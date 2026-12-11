
import pandas as pd
from pathlib import Path
import joblib

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder
from sklearn.pipeline import Pipeline

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "data" / "processed" / "cleaned_hr_data.csv"
MODEL_DIR = PROJECT_ROOT / "models"
OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"

MODEL_DIR.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

# Separate features and target
X = df.drop(columns=["enrollee_id", "target"])
y = df["target"]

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

# Define meaningful category orders
education_order = [
    "Primary School",
    "High School",
    "Graduate",
    "Masters",
    "Phd",
    "Unknown"
]

experience_order = [
    "<1", "1", "2", "3", "4", "5", "6", "7",
    "8", "9", "10", "11", "12", "13", "14",
    "15", "16", "17", "18", "19", "20", ">20",
    "Unknown"
]

company_size_order = [
    "<10", "10/49", "50-99", "100-500",
    "500-999", "1000-4999", "5000-9999",
    "10000+", "Unknown"
]

last_new_job_order = [
    "never", "1", "2", "3", "4", ">4", "Unknown"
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
        ("num", "passthrough", numerical_features),

        ("onehot", OneHotEncoder(handle_unknown="ignore"),
         onehot_features),

        ("ordinal", OrdinalEncoder(
            categories=ordinal_categories,
            handle_unknown="use_encoded_value",
            unknown_value=-1
        ), ordinal_features)
    ]
)

# Fit and transform features
X_encoded = preprocessor.fit_transform(X)

# Convert sparse output to a dense array if needed
if hasattr(X_encoded, "toarray"):
    X_encoded = X_encoded.toarray()

# Create encoded DataFrame
feature_names = preprocessor.get_feature_names_out()

encoded_df = pd.DataFrame(
    X_encoded,
    columns=feature_names
)

# Save encoded features and target
encoded_df["target"] = y.values

output_path = OUTPUT_DIR / "encoded_hr_data.csv"
encoded_df.to_csv(output_path, index=False)

# Save preprocessing pipeline
pipeline_path = MODEL_DIR / "preprocessor.pkl"
joblib.dump(preprocessor, pipeline_path)

# Display results
print("========== ENCODING COMPLETED ==========")
print("Original feature shape:", X.shape)
print("Encoded feature shape:", X_encoded.shape)
print("Final dataset shape:", encoded_df.shape)

print("\nFirst 5 encoded rows:")
print(encoded_df.head())

print("\nEncoded dataset saved:", output_path)
print("Preprocessor saved:", pipeline_path)
