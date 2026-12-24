
import pandas as pd

# Load dataset
df = pd.read_csv(
    "Loan_Default_Analysis.csv",
    low_memory=False
)

print("\n===== DATA QUALITY ASSESSMENT =====")

# 1. Missing value percentage
print("\n1. Missing Value Percentage")

missing = pd.DataFrame({
    "Missing_Count": df.isnull().sum(),
    "Missing_Percentage": (
        df.isnull().sum() / len(df) * 100
    ).round(2)
})

print(missing[missing["Missing_Count"] > 0])

# 2. Completely empty rows
print("\n2. Completely Empty Rows")
print(df.isnull().all(axis=1).sum())

# 3. Duplicate loan IDs
print("\n3. Duplicate Loan IDs")
print(df["id"].duplicated().sum())

# 4. Unique values
print("\n4. Unique Values")

columns = [
    "term",
    "grade",
    "emp_length",
    "home_ownership",
    "verification_status",
    "purpose",
    "loan_status"
]

for col in columns:
    print(f"\n{col}:")
    print(df[col].value_counts(dropna=False).head(20))

# 5. Interest rate format
print("\n5. Interest Rate Samples")
print(df["int_rate"].head(10))

# 6. Date format
print("\n6. Issue Date Samples")
print(df["issue_d"].head(10))

# 7. Numerical summary
print("\n7. Numerical Summary")
print(df.describe().round(2))

print("\n===== ASSESSMENT COMPLETED =====")
