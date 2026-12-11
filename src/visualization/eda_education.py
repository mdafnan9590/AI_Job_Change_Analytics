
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
# 3. EDUCATION COUNTS
# =====================================

print("\n========== EDUCATION COUNTS ==========")
print(df["education_level"].value_counts())

# =====================================
# 4. EDUCATION VS TARGET
# =====================================

education_target = pd.crosstab(
    df["education_level"],
    df["target"]
)

print("\n========== EDUCATION VS TARGET ==========")
print(education_target)

# =====================================
# 5. PERCENTAGE DISTRIBUTION
# =====================================

education_percentage = pd.crosstab(
    df["education_level"],
    df["target"],
    normalize="index"
) * 100

print("\n========== EDUCATION TARGET PERCENTAGES ==========")
print(education_percentage.round(2))

# =====================================
# 6. COUNT CHART
# =====================================

plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="education_level",
    hue="target",
    order=[
        "Primary School",
        "High School",
        "Graduate",
        "Masters",
        "Phd",
        "Unknown"
    ]
)

plt.title("Education Level vs Job Change Intention")
plt.xlabel("Education Level")
plt.ylabel("Number of Candidates")
plt.xticks(rotation=20)
plt.legend(
    title="Target",
    labels=["Not Looking (0)", "Looking (1)"]
)

plt.tight_layout()

count_path = OUTPUT_DIR / "education_target_counts.png"
plt.savefig(count_path, dpi=300)
plt.show()

print("\nCount chart saved:", count_path)

# =====================================
# 7. PERCENTAGE CHART
# =====================================

education_percentage_plot = education_percentage.rename(
    columns={
        0: "Not Looking (0)",
        1: "Looking (1)"
    }
)

education_percentage_plot.plot(
    kind="bar",
    stacked=True,
    figsize=(9, 5)
)

plt.title("Job Change Intention Percentage by Education")
plt.xlabel("Education Level")
plt.ylabel("Percentage")
plt.xticks(rotation=20)
plt.legend(title="Target")
plt.tight_layout()

percentage_path = OUTPUT_DIR / "education_target_percentage.png"
plt.savefig(percentage_path, dpi=300)
plt.show()

print("\nPercentage chart saved:", percentage_path)

print("\nEducation EDA completed!")
