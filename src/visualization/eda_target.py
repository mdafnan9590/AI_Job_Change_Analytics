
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
# 2. LOAD DATASET
# =====================================

df = pd.read_csv(DATA_PATH)

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)

# =====================================
# 3. TARGET DISTRIBUTION
# =====================================

target_counts = df["target"].value_counts().sort_index()

target_percentage = (
    df["target"].value_counts(normalize=True).sort_index() * 100
)

print("\n========== TARGET COUNTS ==========")
print(target_counts)

print("\n========== TARGET PERCENTAGES ==========")
print(target_percentage.round(2))

# =====================================
# 4. CREATE BAR CHART
# =====================================

labels = ["Not Looking for Job Change (0)",
          "Looking for Job Change (1)"]

values = [
    target_counts.get(0, 0),
    target_counts.get(1, 0)
]

plt.figure(figsize=(8, 5))

bars = plt.bar(
    labels,
    values,
    color=["steelblue", "orange"]
)

plt.title("Job Change Intention Distribution")
plt.xlabel("Target Category")
plt.ylabel("Number of Candidates")

plt.xticks(rotation=10)

# Display count on top of each bar
for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{int(height):,}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()

# Save chart
chart_path = OUTPUT_DIR / "target_distribution.png"
plt.savefig(chart_path, dpi=300)

plt.show()

print("\nChart saved successfully!")
print("Location:", chart_path)

# =====================================
# 5. BUSINESS INTERPRETATION
# =====================================

print("\n========== BUSINESS INTERPRETATION ==========")

print(
    f"{target_percentage.get(0, 0):.2f}% "
    "of candidates are not looking for a job change."
)

print(
    f"{target_percentage.get(1, 0):.2f}% "
    "of candidates are looking for a job change."
)
