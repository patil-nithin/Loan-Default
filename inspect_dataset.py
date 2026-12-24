
import pandas as pd

file_path = "Loan_Default_Analysis.csv"

print("Loading prepared dataset...")

df = pd.read_csv(file_path, low_memory=False)

print("\n========== DATASET OVERVIEW ==========")

print("\n1. Dataset Shape:")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\n2. Column Names:")
print(df.columns.tolist())

print("\n3. First 5 Records:")
print(df.head())

print("\n4. Dataset Information:")
df.info()

print("\n5. Missing Values:")
print(df.isnull().sum())

print("\n6. Loan Status Distribution:")
print(df["loan_status"].value_counts(dropna=False))

print("\n7. Duplicate Records:")
print("Duplicate rows:", df.duplicated().sum())
