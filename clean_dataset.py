
import pandas as pd

# Load original dataset
df = pd.read_csv(
    "Loan_Default_Analysis.csv",
    low_memory=False
)

print("Original shape:", df.shape)

# 1. Remove the completely blank record, if present
# Check rows missing loan ID
print("Missing loan IDs:", df["id"].isna().sum())

# 2. Convert interest rate into numeric
df["int_rate"] = (
    df["int_rate"]
    .astype("string")
    .str.replace("%", "", regex=False)
)

df["int_rate"] = pd.to_numeric(
    df["int_rate"], errors="coerce"
)

# 3. Convert issue date
df["issue_d"] = pd.to_datetime(
    df["issue_d"],
    format="%b-%Y",
    errors="coerce"
)

# 4. Handle missing employment length
df["emp_length"] = df["emp_length"].fillna("Unknown")

# 5. Check DTI values
print("\nDTI values below zero:")
print((df["dti"] < 0).sum())

print("\nDTI values above 100:")
print((df["dti"] > 100).sum())

# 6. Check loan status categories
print("\nLoan status counts:")
print(df["loan_status"].value_counts(dropna=False))

# Save cleaned dataset
df.to_csv(
    "Loan_Default_Cleaned.csv",
    index=False
)

print("\nCleaned dataset shape:", df.shape)
print("Cleaning step completed!")
