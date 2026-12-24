
import pandas as pd

df = pd.read_csv(
    "Loan_Default_Cleaned.csv",
    low_memory=False
)

# 1. Investigate negative DTI
print("Negative DTI records:")
print(df[df["dti"] < 0][
    ["id", "dti", "annual_inc", "loan_status"]
])

# 2. Investigate DTI above 100
print("\nDTI above 100:")
print(
    df[df["dti"] > 100][
        ["id", "dti", "annual_inc", "loan_status"]
    ].head(10)
)

# 3. Check DTI distribution
print("\nDTI statistics:")
print(df["dti"].describe())

# 4. Investigate missing loan status
print("\nMissing loan status records:")
print(df[df["loan_status"].isna()])

# 5. Examine special loan statuses
special_statuses = [
    "Default",
    "Does not meet the credit policy. Status:Fully Paid",
    "Does not meet the credit policy. Status:Charged Off"
]

print("\nSpecial loan status records:")
print(
    df[df["loan_status"].isin(special_statuses)][
        ["id", "loan_amnt", "grade", "loan_status"]
    ].head(20)
)

print("\nInvestigation completed!")
