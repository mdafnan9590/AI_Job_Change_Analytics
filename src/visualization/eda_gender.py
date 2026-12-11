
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

# =====================================
# 3. GENDER COUNTS
# =====================================

print("\n========== GENDER COUNTS ==========")
print(df["gender"].value_counts())

# =====================================
# 4. JOB CHANGE BY GENDER
# =====================================

gender_target = pd.crosstab(
    df["gender"],
    df["target"]
)

print("\n========== GENDER VS TARGET ==========")
print(gender_target)

# =====================================
# 5. PERCENTAGE DISTRIBUTION
# =====================================

gender_percentage = pd.crosstab(
    df["gender"],
    df["target"],
    normalize="index"
) * 100

print("\n========== GENDER TARGET PERCENTAGES ==========")
print(gender_percentage.round(2))

# =====================================
# 6. CREATE COUNT CHART
# =====================================

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="gender",
    hue="target"
)

plt.title("Gender vs Job Change Intention")
plt.xlabel("Gender")
plt.ylabel("Number of Candidates")

plt.legend(
    title="Target",
    labels=["Not Looking (0)", "Looking (1)"]
)

plt.tight_layout()

# Save chart
chart_path = OUTPUT_DIR / "gender_target_counts.png"
plt.savefig(chart_path, dpi=300)

plt.show()

print("\nCount chart saved:", chart_path)

# =====================================
# 7. CREATE PERCENTAGE CHART
# =====================================

gender_percentage_plot = gender_percentage.rename(
    columns={
        0: "Not Looking (0)",
        1: "Looking (1)"
    }
)

gender_percentage_plot.plot(
    kind="bar",
    stacked=True,
    figsize=(8, 5)
)

plt.title("Job Change Intention Percentage by Gender")
plt.xlabel("Gender")
plt.ylabel("Percentage")
plt.legend(title="Target")
plt.xticks(rotation=0)
plt.tight_layout()

# Save chart
percentage_path = OUTPUT_DIR / "gender_target_percentage.png"
plt.savefig(percentage_path, dpi=300)

plt.show()

print("\nPercentage chart saved:", percentage_path)

print("\nGender EDA completed!")
