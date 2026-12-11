
import pandas as pd
import joblib

from sklearn.model_selection import StratifiedKFold, cross_validate

# --------------------------------------------------
# 1. Load training data
# --------------------------------------------------

data = pd.read_csv("data/processed/train_encoded.csv")

X_train = data.drop(columns=["target"])
y_train = data["target"]

print("Training data loaded successfully!")
print("Features shape:", X_train.shape)
print("Target shape:", y_train.shape)

# --------------------------------------------------
# 2. Load the selected tuned model
# --------------------------------------------------

model = joblib.load("models/tuned_random_forest.pkl")

print("\nTuned Random Forest loaded successfully!")

# --------------------------------------------------
# 3. Configure 5-Fold Cross-Validation
# --------------------------------------------------

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

# --------------------------------------------------
# 4. Evaluate model using multiple metrics
# --------------------------------------------------

scoring = {
    "accuracy": "accuracy",
    "precision": "precision",
    "recall": "recall",
    "f1": "f1"
}

results = cross_validate(
    model,
    X_train,
    y_train,
    cv=cv,
    scoring=scoring,
    return_train_score=True,
    n_jobs=1
)

# --------------------------------------------------
# 5. Display validation results
# --------------------------------------------------

print("\n========== 5-FOLD CROSS-VALIDATION RESULTS ==========")

for metric in scoring:
    scores = results[f"test_{metric}"]

    print(f"\n{metric.upper()}")
    print("Individual fold scores:", scores.round(4))
    print("Mean score:", round(scores.mean(), 4))
    print("Standard deviation:", round(scores.std(), 4))

# --------------------------------------------------
# 6. Compare training and validation F1
# --------------------------------------------------

train_f1 = results["train_f1"].mean()
validation_f1 = results["test_f1"].mean()

print("\n========== TRAINING VS VALIDATION ==========")
print("Average Training F1:", round(train_f1, 4))
print("Average Validation F1:", round(validation_f1, 4))
print("F1 Performance Gap:", round(train_f1 - validation_f1, 4))

# --------------------------------------------------
# 7. Save validation results
# --------------------------------------------------

validation_report = pd.DataFrame({
    "Fold": range(1, 6),
    "Accuracy": results["test_accuracy"],
    "Precision": results["test_precision"],
    "Recall": results["test_recall"],
    "F1": results["test_f1"]
})

validation_report.to_csv(
    "reports/final_validation_results.csv",
    index=False
)

print("\nValidation report saved successfully!")
print("Location: reports/final_validation_results.csv")

print("\n========== FINAL VALIDATION COMPLETED ==========")
