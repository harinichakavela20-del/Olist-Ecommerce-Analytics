
import pandas as pd
from pathlib import Path

# Location of the original Olist CSV files
DATA_PATH = Path(__file__).resolve().parent
# Find all CSV files
csv_files = sorted(DATA_PATH.glob("*.csv"))

print("=" * 60)
print("OLIST DATASET INSPECTION")
print("=" * 60)

if not csv_files:
    print("No CSV files found. Please check the data/raw folder.")
else:
    print(f"\nTotal CSV files found: {len(csv_files)}")

    for file in csv_files:
        print("\n" + "=" * 60)
        print(f"FILE NAME: {file.name}")
        print("=" * 60)

        # Load CSV file
        df = pd.read_csv(file)

        # Basic information
        print(f"\nNumber of rows: {df.shape[0]}")
        print(f"Number of columns: {df.shape[1]}")

        print("\nColumn names:")
        print(df.columns.tolist())

        print("\nData types:")
        print(df.dtypes)

        print("\nMissing values:")
        print(df.isnull().sum())

        print("\nFirst 5 records:")
        print(df.head())

print("\nDataset inspection completed!")
