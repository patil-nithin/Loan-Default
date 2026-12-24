
import pandas as pd

df = pd.read_csv(
    "Loan_Default_Analysis_Final.csv",
    low_memory=False
)

# Count loan outcomes
outcomes = df["loan_outcome"].value_counts()

default_loans = outcomes["Default"]
non_default_loans = outcomes["Non-Default"]

# Calculate default rate
completed_loans = default_loans + non_default_loans

default_rate = (
    default_loans / completed_loans
) * 100

print("===== LOAN DEFAULT KPI =====")

print("Default Loans:", default_loans)
print("Non-Default Loans:", non_default_loans)
print("Completed Outcome Loans:", completed_loans)

print("Historical Default Rate:",
      round(default_rate, 2), "%")
