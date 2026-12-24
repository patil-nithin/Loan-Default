
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Load dataset
df = pd.read_csv(
    "Loan_Default_Analysis_Final.csv",
    low_memory=False
)

# Step 2: Keep completed loans only
completed = df[
    df["loan_outcome"].isin(
        ["Default", "Non-Default"]
    )
].copy()

# Step 3: Convert DTI into numeric values
completed["dti"] = pd.to_numeric(
    completed["dti"],
    errors="coerce"
)

# Step 4: Remove missing and invalid DTI values
completed = completed[
    completed["dti"].notna()
    & (completed["dti"] >= 0)
    & (completed["dti"] != 999)
].copy()

# Step 5: Create DTI groups
bins = [
    0, 10, 20, 30, 40, 50, 100, float("inf")
]

labels = [
    "0-10%",
    "10-20%",
    "20-30%",
    "30-40%",
    "40-50%",
    "50-100%",
    "100%+"
]

completed["DTI_Group"] = pd.cut(
    completed["dti"],
    bins=bins,
    labels=labels,
    right=False
)

# Step 6: Calculate default rate by DTI
dti_analysis = completed.groupby(
    "DTI_Group",
    observed=False
).agg(
    Total_Loans=("loan_outcome", "count"),

    Default_Loans=(
        "loan_outcome",
        lambda x: (x == "Default").sum()
    )
)

# Step 7: Calculate default percentage
dti_analysis["Default_Rate"] = (
    dti_analysis["Default_Loans"]
    / dti_analysis["Total_Loans"]
) * 100

# Step 8: Remove empty groups
dti_analysis = dti_analysis[
    dti_analysis["Total_Loans"] > 0
]

# Step 9: Display results
print("===== DEFAULT RATE BY DTI =====")

print(dti_analysis.round(2))

# Step 10: Create bar chart
plt.figure(figsize=(10, 5))

sns.barplot(
    x=dti_analysis.index.astype(str),
    y=dti_analysis["Default_Rate"]
)

plt.title("Historical Default Rate by DTI")

plt.xlabel("Debt-to-Income Ratio Group")

plt.ylabel("Default Rate (%)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()
