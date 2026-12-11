
import pandas as pd
import matplotlib.pyplot as plt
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
# 3. EXPERIENCE COUNTS
# =====================================

print("\n========== EXPERIENCE COUNTS ==========")
print(df["experience"].value_counts())

# =====================================
# 4. ORDER EXPERIENCE CATEGORIES
# =====================================

experience_order = [
    "<1", "1", "2", "3", "4", "5",
    "6", "7", "8", "9", "10",
    "11", "12", "13", "14", "15",
    "16", "17", "18", "19", "20",
    ">20", "Unknown"
]

df["experience"] = pd.Categorical(
    df["experience"],
    categories=experience_order,
    ordered=True
)

# =====================================
# 5. EXPERIENCE VS TARGET
# =====================================

experience_target = pd.crosstab(
    df["experience"],
    df["target"]
)

print("\n========== EXPERIENCE VS TARGET ==========")
print(experience_target)

# =====================================
# 6. PERCENTAGE DISTRIBUTION
# =====================================

experience_percentage = pd.crosstab(
    df["experience"],
    df["target"],
    normalize="index"
) * 100

print("\n========== EXPERIENCE TARGET PERCENTAGES ==========")
print(experience_percentage.round(2))

# =====================================
# 7. COUNT CHART
# =====================================

experience_target.plot(
    kind="bar",
    figsize=(12, 6)
)

plt.title("Work Experience vs Job Change Intention")
plt.xlabel("Years of Experience")
plt.ylabel("Number of Candidates")
plt.legend(
    title="Target",
    labels=["Not Looking (0)", "Looking (1)"]
)
plt.xticks(rotation=45)
plt.tight_layout()

count_path = OUTPUT_DIR / "experience_target_counts.png"
plt.savefig(count_path, dpi=300)
plt.show()

print("\nCount chart saved:", count_path)

# =====================================
# 8. PERCENTAGE CHART
# =====================================

experience_percentage.rename(
    columns={
        0: "Not Looking (0)",
        1: "Looking (1)"
    }
).plot(
    kind="bar",
    stacked=True,
    figsize=(12, 6)
)

plt.title("Job Change Intention Percentage by Experience")
plt.xlabel("Years of Experience")
plt.ylabel("Percentage")
plt.legend(title="Target")
plt.xticks(rotation=45)
plt.tight_layout()

percentage_path = OUTPUT_DIR / "experience_target_percentage.png"
plt.savefig(percentage_path, dpi=300)
plt.show()

print("\nPercentage chart saved:", percentage_path)

print("\nExperience EDA completed!")
