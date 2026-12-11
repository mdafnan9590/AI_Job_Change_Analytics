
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
# 3. SELECT NUMERICAL FEATURES
# =====================================

numeric_df = df[
    [
        "city_development_index",
        "training_hours",
        "target"
    ]
]

# =====================================
# 4. CORRELATION MATRIX
# =====================================

correlation_matrix = numeric_df.corr()

print("\n========== CORRELATION MATRIX ==========")
print(correlation_matrix.round(4))

# =====================================
# 5. CORRELATION HEATMAP
# =====================================

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Correlation Heatmap")
plt.tight_layout()

heatmap_path = OUTPUT_DIR / "correlation_heatmap.png"
plt.savefig(heatmap_path, dpi=300)
plt.show()

print("\nHeatmap saved:", heatmap_path)

print("\nCorrelation analysis completed!")
