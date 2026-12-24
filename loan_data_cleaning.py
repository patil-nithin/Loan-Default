
import pandas as pd
import zipfile

input_file = "Loan_status_2007-2020Q3.gzip.zip"
output_file = "Loan_Default_Analysis.csv"

required_columns = [
    "id", "loan_amnt", "term", "int_rate",
    "installment", "grade", "sub_grade",
    "emp_length", "home_ownership", "annual_inc",
    "verification_status", "issue_d", "loan_status",
    "purpose", "dti", "delinq_2yrs",
    "fico_range_low", "fico_range_high",
    "open_acc", "total_acc", "total_pymnt",
    "total_rec_prncp", "total_rec_int",
    "recoveries", "out_prncp"
]

first_chunk = True
total_rows = 0

print("Opening ZIP archive...")

with zipfile.ZipFile(input_file, "r") as archive:

    with archive.open("Loan_status_2007-2020Q3.gzip") as csv_file:

        for chunk in pd.read_csv(
            csv_file,
            chunksize=100000,
            low_memory=False
        ):

            # Select available project columns
            available = [
                col for col in required_columns
                if col in chunk.columns
            ]

            chunk = chunk[available]

            chunk.to_csv(
                output_file,
                mode="w" if first_chunk else "a",
                header=first_chunk,
                index=False
            )

            total_rows += len(chunk)
            first_chunk = False

            print(f"Processed {total_rows:,} rows")

print("\nDataset preparation completed!")
print(f"Total rows processed: {total_rows:,}")
print(f"Saved as: {output_file}")



