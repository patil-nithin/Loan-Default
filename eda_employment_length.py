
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

# Step 3: Remove missing employment length
completed = completed[
    completed["emp_length"].notna()
].copy()

# Step 4: Clean employment length values
completed["emp_length"] = (
    completed["emp_length"]
    .astype(str)
    .str.replace(" years", "", regex=False)
    .str.replace(" year", "", regex=False)
    .str.replace("+", "", regex=False)
    .str.strip()
)

# Step 5: Convert employment length into categories
completed["emp_length"] = completed[
    "emp_length"
].replace({
    "< 1": "Less than 1 year",
    "10": "10+ years"
})

# Step 6: Define the correct category order
emp_order = [
    "Less than 1 year",
    "1",
    "2",
    "3",
    "4",
    "5",
    "6",
    "7",
    "8",
    "9",
    "10+ years"
]

completed = completed[
    completed["emp_length"].isin(emp_order)
].copy()

# Step 7: Calculate default rate
employment_analysis = completed.groupby(
    "emp_length"
).agg(
    Total_Loans=("loan_outcome", "count"),

    Default_Loans=(
        "loan_outcome",
        lambda x: (x == "Default").sum()
    )
)

# Step 8: Calculate default percentage
employment_analysis["Default_Rate"] = (
    employment_analysis["Default_Loans"]
    / employment_analysis["Total_Loans"]
) * 100

# Step 9: Arrange categories in correct order
employment_analysis = employment_analysis.reindex(
    [x for x in emp_order if x in employment_analysis.index]
)

# Step 10: Display results
print("===== DEFAULT RATE BY EMPLOYMENT LENGTH =====")

print(employment_analysis.round(2))

# Step 11: Create bar chart
plt.figure(figsize=(12, 5))

sns.barplot(
    x=employment_analysis.index,
    y=employment_analysis["Default_Rate"]
)

plt.title("Historical Default Rate by Employment Length")

plt.xlabel("Employment Length")

plt.ylabel("Default Rate (%)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()
