
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(
    "Loan_Default_Analysis_Final.csv",
    low_memory=False
)

# Keep only loans with completed outcomes
completed = df[
    df["loan_outcome"].isin(["Default", "Non-Default"])
].copy()

# Calculate default rate by grade
grade_analysis = completed.groupby("grade").agg(
    Total_Loans=("loan_outcome", "count"),
    Default_Loans=(
        "loan_outcome",
        lambda x: (x == "Default").sum()
    )
)

grade_analysis["Default_Rate"] = (
    grade_analysis["Default_Loans"]
    / grade_analysis["Total_Loans"]
) * 100

grade_analysis = grade_analysis.sort_values(
    "Default_Rate",
    ascending=False
)

print("===== DEFAULT RATE BY LOAN GRADE =====")
print(grade_analysis.round(2))

# Create bar chart
plt.figure(figsize=(10, 5))

sns.barplot(
    x=grade_analysis.index,
    y=grade_analysis["Default_Rate"]
)

plt.title("Historical Default Rate by Loan Grade")
plt.xlabel("Loan Grade")
plt.ylabel("Default Rate (%)")

plt.tight_layout()
plt.show()
