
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

# Step 3: Convert annual income into numeric values
completed["annual_inc"] = pd.to_numeric(
    completed["annual_inc"],
    errors="coerce"
)

# Step 4: Remove missing and invalid income values
completed = completed[
    completed["annual_inc"].notna()
    & (completed["annual_inc"] > 0)
].copy()

# Step 5: Create annual income groups
bins = [
    0,
    30000,
    50000,
    75000,
    100000,
    150000,
    float("inf")
]

labels = [
    "Below 30K",
    "30K-50K",
    "50K-75K",
    "75K-100K",
    "100K-150K",
    "150K+"
]

completed["Income_Group"] = pd.cut(
    completed["annual_inc"],
    bins=bins,
    labels=labels,
    right=False
)

# Step 6: Calculate default rate by income group
income_analysis = completed.groupby(
    "Income_Group",
    observed=False
).agg(
    Total_Loans=("loan_outcome", "count"),

    Default_Loans=(
        "loan_outcome",
        lambda x: (x == "Default").sum()
    )
)

# Step 7: Calculate default percentage
income_analysis["Default_Rate"] = (
    income_analysis["Default_Loans"]
    / income_analysis["Total_Loans"]
) * 100

# Step 8: Remove empty income groups
income_analysis = income_analysis[
    income_analysis["Total_Loans"] > 0
]

# Step 9: Display results
print("===== DEFAULT RATE BY ANNUAL INCOME =====")

print(income_analysis.round(2))

# Step 10: Create bar chart
plt.figure(figsize=(10, 5))

sns.barplot(
    x=income_analysis.index.astype(str),
    y=income_analysis["Default_Rate"]
)

plt.title("Historical Default Rate by Annual Income")

plt.xlabel("Annual Income Group")

plt.ylabel("Default Rate (%)")

plt.xticks(rotation=30)

plt.tight_layout()

plt.show()
