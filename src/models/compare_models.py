
import pandas as pd

# Model evaluation results
results = {
    "Model": [
        "Logistic Regression",
        "Random Forest",
        "Gradient Boosting"
    ],
    "Accuracy": [
        0.7808,
        0.7803,
        0.7928
    ],
    "Precision": [
        0.6000,
        0.5488,
        0.5910
    ],
    "Recall": [
        0.3613,
        0.6649,
        0.5476
    ],
    "F1_Score": [
        0.4510,
        0.6013,
        0.5685
    ]
}

df = pd.DataFrame(results)

print("\n========== MODEL COMPARISON ==========")
print(df.to_string(index=False))

# Save comparison report
df.to_csv(
    "reports/model_comparison.csv",
    index=False
)

print("\nModel comparison report saved successfully!")
print("Location: reports/model_comparison.csv")
