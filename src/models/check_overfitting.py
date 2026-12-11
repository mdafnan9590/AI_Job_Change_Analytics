
import pandas as pd
import joblib

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

# Load encoded datasets
train_data = pd.read_csv("data/processed/train_encoded.csv")
test_data = pd.read_csv("data/processed/test_encoded.csv")

# Separate features and target
X_train = train_data.drop(columns=["target"])
y_train = train_data["target"]

X_test = test_data.drop(columns=["target"])
y_test = test_data["target"]

# Load tuned Random Forest model
model = joblib.load("models/tuned_random_forest.pkl")

# Predictions
train_predictions = model.predict(X_train)
test_predictions = model.predict(X_test)

# Calculate training metrics
train_accuracy = accuracy_score(y_train, train_predictions)
train_f1 = f1_score(y_train, train_predictions)

# Calculate testing metrics
test_accuracy = accuracy_score(y_test, test_predictions)
test_f1 = f1_score(y_test, test_predictions)

# Display results
print("\n========== OVERFITTING CHECK ==========")

print("\nTraining Performance")
print("Accuracy:", round(train_accuracy, 4))
print("F1 Score:", round(train_f1, 4))

print("\nTesting Performance")
print("Accuracy:", round(test_accuracy, 4))
print("F1 Score:", round(test_f1, 4))

print("\n========== PERFORMANCE GAP ==========")

print(
    "Accuracy Gap:",
    round(train_accuracy - test_accuracy, 4)
)

print(
    "F1 Score Gap:",
    round(train_f1 - test_f1, 4)
)

print("\nOverfitting check completed!")
