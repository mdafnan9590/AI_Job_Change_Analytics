
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# =====================================
# 1. PROJECT PATHS
# =====================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "cleaned_hr_data.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "reports" / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# =====================================
# 2. LOAD DATA
# =====================================

df = pd.read_csv(DATA_PATH)

print("Dataset loaded successfully!")
print("Shape:", df.shape)

# =====================================
# 3. TRAINING HOURS SUMMARY
# =====================================

print("\n========== TRAINING HOURS SUMMARY ==========")
print(df["training_hours"].describe())

# =====================================
# 4. TRAINING HOURS BY TARGET
# =====================================

print("\n========== TRAINING HOURS BY TARGET ==========")

training_summary = df.groupby("target")["training_hours"].agg(
    ["count", "mean", "median", "min", "max"]
)

print(training_summary.round(2))

# =====================================
# 5. BOXPLOT
# =====================================

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="target",
    y="training_hours"
)

plt.title("Training Hours vs Job Change Intention")
plt.xlabel("Target (0 = Not Looking, 1 = Looking)")
plt.ylabel("Training Hours")

plt.tight_layout()

boxplot_path = OUTPUT_DIR / "training_hours_boxplot.png"
plt.savefig(boxplot_path, dpi=300)
plt.show()

print("\nBoxplot saved:", boxplot_path)

# =====================================
# 6. HISTOGRAM
# =====================================

plt.figure(figsize=(9, 5))

sns.histplot(
    data=df,
    x="training_hours",
    hue="target",
    bins=40,
    kde=True,
    element="step",
    stat="density",
    common_norm=False
)

plt.title("Distribution of Training Hours by Target")
plt.xlabel("Training Hours")
plt.ylabel("Density")

plt.tight_layout()

histogram_path = OUTPUT_DIR / "training_hours_distribution.png"
plt.savefig(histogram_path, dpi=300)
plt.show()

print("\nHistogram saved:", histogram_path)

print("\nTraining hours EDA completed!")
