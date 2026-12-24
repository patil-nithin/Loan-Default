
import pandas as pd

df = pd.read_csv(
    "Loan_Default_Cleaned.csv",
    low_memory=False
)

print("Before cleaning:", df.shape)

# 1. Remove the non-loan descriptive row
df = df[
    df["id"] != "Loans that do not meet the credit policy"
].copy()

# 2. Convert negative DTI (-1) to missing
df.loc[df["dti"] < 0, "dti"] = pd.NA

# 3. Investigate DTI = 999 separately
print("\nNumber of DTI values equal to 999:")
print((df["dti"] == 999).sum())

# 4. Check DTI above 100, excluding 999
print("\nDTI above 100, excluding 999:")
print(((df["dti"] > 100) & (df["dti"] != 999)).sum())

# 5. Verify missing loan status
print("\nMissing loan status:")
print(df["loan_status"].isna().sum())

# 6. Verify dataset
print("\nFinal shape:", df.shape)
print("\nLoan status distribution:")
print(df["loan_status"].value_counts(dropna=False))

# Save new dataset
df.to_csv(
    "Loan_Default_Cleaned_v2.csv",
    index=False
)

print("\nInitial cleaning finalized!")
