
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

# Step 3: Remove missing home ownership values
completed = completed[
    completed["home_ownership"].notna()
].copy()

# Step 4: Calculate default rate
ownership_analysis = completed.groupby(
    "home_ownership"
).agg(
    Total_Loans=("loan_outcome", "count"),

    Default_Loans=(
        "loan_outcome",
        lambda x: (x == "Default").sum()
    )
)

# Step 5: Calculate default percentage
ownership_analysis["Default_Rate"] = (
    ownership_analysis["Default_Loans"]
    / ownership_analysis["Total_Loans"]
) * 100

# Step 6: Sort by default rate
ownership_analysis = ownership_analysis.sort_values(
    "Default_Rate",
    ascending=False
)

# Step 7: Display results
print("===== DEFAULT RATE BY HOME OWNERSHIP =====")

print(ownership_analysis.round(2))

# Step 8: Create bar chart
plt.figure(figsize=(10, 5))

sns.barplot(
    x=ownership_analysis.index,
    y=ownership_analysis["Default_Rate"]
)

plt.title("Historical Default Rate by Home Ownership")

plt.xlabel("Home Ownership")

plt.ylabel("Default Rate (%)")

plt.xticks(rotation=30)

plt.tight_layout()

plt.show()
