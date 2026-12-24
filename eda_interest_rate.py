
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

# Step 3: Convert interest rate into numeric values
completed["int_rate"] = (
    completed["int_rate"]
    .astype(str)
    .str.replace("%", "", regex=False)
)

completed["int_rate"] = pd.to_numeric(
    completed["int_rate"],
    errors="coerce"
)

# Step 4: Create interest rate groups
bins = [0, 5, 10, 15, 20, 25, 30, 100]

labels = [
    "0-5%",
    "5-10%",
    "10-15%",
    "15-20%",
    "20-25%",
    "25-30%",
    "30%+"
]

completed["Interest_Group"] = pd.cut(
    completed["int_rate"],
    bins=bins,
    labels=labels,
    right=False
)

# Step 5: Calculate default rate
interest_analysis = completed.groupby(
    "Interest_Group",
    observed=False
).agg(
    Total_Loans=("loan_outcome", "count"),

    Default_Loans=(
        "loan_outcome",
        lambda x: (x == "Default").sum()
    )
)

# Step 6: Calculate default percentage
interest_analysis["Default_Rate"] = (
    interest_analysis["Default_Loans"]
    / interest_analysis["Total_Loans"]
) * 100

# Step 7: Remove groups with zero loans
interest_analysis = interest_analysis[
    interest_analysis["Total_Loans"] > 0
]

# Step 8: Print results
print("===== DEFAULT RATE BY INTEREST RATE =====")
print(interest_analysis.round(2))

# Step 9: Create bar chart
plt.figure(figsize=(10, 5))

sns.barplot(
    x=interest_analysis.index.astype(str),
    y=interest_analysis["Default_Rate"]
)

plt.title("Default Rate by Interest Rate")
plt.xlabel("Interest Rate Group")
plt.ylabel("Default Rate (%)")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()

