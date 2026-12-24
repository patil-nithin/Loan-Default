
import pandas as pd

df = pd.read_csv(
    "Loan_Default_Cleaned_v2.csv",
    low_memory=False
)

# Create standardized loan outcome
outcome_mapping = {
    "Fully Paid": "Non-Default",
    "Charged Off": "Default",
    "Default": "Default",

    "Does not meet the credit policy. Status:Fully Paid":
        "Non-Default",

    "Does not meet the credit policy. Status:Charged Off":
        "Default",

    "Current": "Ongoing",
    "Late (31-120 days)": "Ongoing",
    "Late (16-30 days)": "Ongoing",
    "In Grace Period": "Ongoing",
    "Issued": "Ongoing"
}

df["loan_outcome"] = df["loan_status"].map(outcome_mapping)

print("Loan outcome distribution:")
print(df["loan_outcome"].value_counts(dropna=False))

# Save analytical dataset
df.to_csv(
    "Loan_Default_Analysis_Final.csv",
    index=False
)

print("\nFinal analytical dataset shape:", df.shape)
print("Analytical columns created!")
