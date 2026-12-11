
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
# 3. COMPANY SIZE COUNTS
# =====================================

print("\n========== COMPANY SIZE COUNTS ==========")
print(df["company_size"].value_counts())

# =====================================
# 4. ORDER COMPANY SIZE
# =====================================

company_order = [
    "<10",
    "10/49",
    "50-99",
    "100-500",
    "500-999",
    "1000-4999",
    "5000-9999",
    "10000+",
    "Unknown"
]

df["company_size"] = pd.Categorical(
    df["company_size"],
    categories=company_order,
    ordered=True
)

# =====================================
# 5. COMPANY SIZE VS TARGET
# =====================================

company_target = pd.crosstab(
    df["company_size"],
    df["target"]
)

print("\n========== COMPANY SIZE VS TARGET ==========")
print(company_target)

# =====================================
# 6. PERCENTAGE DISTRIBUTION
# =====================================

company_percentage = pd.crosstab(
    df["company_size"],
    df["target"],
    normalize="index"
) * 100

print("\n========== COMPANY SIZE TARGET PERCENTAGES ==========")
print(company_percentage.round(2))

# =====================================
# 7. COUNT CHART
# =====================================

company_target.plot(
    kind="bar",
    figsize=(12, 6)
)

plt.title("Company Size vs Job Change Intention")
plt.xlabel("Company Size")
plt.ylabel("Number of Candidates")
plt.legend(
    title="Target",
    labels=["Not Looking (0)", "Looking (1)"]
)

plt.xticks(rotation=30)
plt.tight_layout()

count_path = OUTPUT_DIR / "company_size_target_counts.png"
plt.savefig(count_path, dpi=300)
plt.show()

print("\nCount chart saved:", count_path)

# =====================================
# 8. PERCENTAGE CHART
# =====================================

company_percentage.rename(
    columns={
        0: "Not Looking (0)",
        1: "Looking (1)"
    }
).plot(
    kind="bar",
    stacked=True,
    figsize=(12, 6)
)

plt.title("Job Change Intention Percentage by Company Size")
plt.xlabel("Company Size")
plt.ylabel("Percentage")
plt.legend(title="Target")
plt.xticks(rotation=30)
plt.tight_layout()

percentage_path = OUTPUT_DIR / "company_size_target_percentage.png"
plt.savefig(percentage_path, dpi=300)
plt.show()

print("\nPercentage chart saved:", percentage_path)

print("\nCompany size EDA completed!")
