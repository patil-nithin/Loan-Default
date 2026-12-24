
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

# Step 3: Remove missing loan purposes
completed = completed[
    completed["purpose"].notna()
].copy()

# Step 4: Calculate default rate by loan purpose
purpose_analysis = completed.groupby(
    "purpose"
).agg(
    Total_Loans=("loan_outcome", "count"),

    Default_Loans=(
        "loan_outcome",
        lambda x: (x == "Default").sum()
    )
)

# Step 5: Calculate default percentage
purpose_analysis["Default_Rate"] = (
    purpose_analysis["Default_Loans"]
    / purpose_analysis["Total_Loans"]
) * 100

# Step 6: Sort by default rate
purpose_analysis = purpose_analysis.sort_values(
    "Default_Rate",
    ascending=False
)

# Step 7: Display results
print("===== DEFAULT RATE BY LOAN PURPOSE =====")

print(purpose_analysis.round(2))

# Step 8: Create bar chart
plt.figure(figsize=(12, 6))

sns.barplot(
    x=purpose_analysis.index,
    y=purpose_analysis["Default_Rate"]
)

plt.title("Historical Default Rate by Loan Purpose")

plt.xlabel("Loan Purpose")

plt.ylabel("Default Rate (%)")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.show()
