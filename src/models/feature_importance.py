
import pandas as pd
import joblib
import matplotlib.pyplot as plt

# Load training data
train_data = pd.read_csv("data/processed/train_encoded.csv")

# Separate features and target
X_train = train_data.drop(columns=["target"])

# Load tuned Random Forest model
model = joblib.load("models/tuned_random_forest.pkl")

# Extract feature importance
importance = model.feature_importances_

# Create DataFrame
feature_importance = pd.DataFrame({
    "Feature": X_train.columns,
    "Importance": importance
})

# Sort by importance
feature_importance = feature_importance.sort_values(
    by="Importance",
    ascending=False
)

# Display top 15 features
top_features = feature_importance.head(15)

print("\n========== TOP 15 FEATURE IMPORTANCE ==========")
print(top_features.to_string(index=False))

# Save complete feature importance
feature_importance.to_csv(
    "reports/feature_importance.csv",
    index=False
)

# Create visualization
plt.figure(figsize=(12, 8))

plt.barh(
    top_features["Feature"],
    top_features["Importance"]
)

plt.xlabel("Feature Importance")
plt.ylabel("Features")
plt.title("Top 15 Important Features - Tuned Random Forest")

plt.gca().invert_yaxis()

plt.tight_layout()

# Save chart
plt.savefig(
    "reports/figures/feature_importance.png",
    dpi=300
)

plt.show()

print("\nFeature importance CSV saved successfully!")
print("Feature importance chart saved successfully!")
print("\nFeature importance analysis completed!")
