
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
# 3. CITY DEVELOPMENT SUMMARY
# =====================================

print("\n========== CITY DEVELOPMENT SUMMARY ==========")
print(df["city_development_index"].describe())

# =====================================
# 4. CITY DEVELOPMENT BY TARGET
# =====================================

print("\n========== CITY DEVELOPMENT BY TARGET ==========")

city_summary = df.groupby("target")["city_development_index"].agg(
    ["count", "mean", "median", "min", "max"]
)

print(city_summary.round(4))

# =====================================
# 5. BOXPLOT
# =====================================

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="target",
    y="city_development_index"
)

plt.title("City Development Index vs Job Change Intention")
plt.xlabel("Target (0 = Not Looking, 1 = Looking)")
plt.ylabel("City Development Index")

plt.tight_layout()

boxplot_path = OUTPUT_DIR / "city_development_boxplot.png"
plt.savefig(boxplot_path, dpi=300)
plt.show()

print("\nBoxplot saved:", boxplot_path)

# =====================================
# 6. HISTOGRAM
# =====================================

plt.figure(figsize=(9, 5))

sns.histplot(
    data=df,
    x="city_development_index",
    hue="target",
    bins=30,
    kde=True,
    element="step",
    stat="density",
    common_norm=False
)

plt.title("City Development Index Distribution by Target")
plt.xlabel("City Development Index")
plt.ylabel("Density")

plt.tight_layout()

histogram_path = OUTPUT_DIR / "city_development_distribution.png"
plt.savefig(histogram_path, dpi=300)
plt.show()

print("\nHistogram saved:", histogram_path)

print("\nCity development EDA completed!")
