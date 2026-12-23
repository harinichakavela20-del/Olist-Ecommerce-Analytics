import pandas as pd
from pathlib import Path

BASE_PATH = Path(__file__).resolve().parent
CLEANED_PATH = BASE_PATH / "cleaned_data"

print("=" * 65)
print("CLEANED DATA VALIDATION")
print("=" * 65)

csv_files = sorted(CLEANED_PATH.glob("*.csv"))

for file in csv_files:
    if file.name == "olist_order_reviews_dataset.csv":
        df = pd.read_csv(file, encoding="latin1")
    else:
        df = pd.read_csv(file)

    print(f"\nFILE: {file.name}")
    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")
    print(f"Missing values: {df.isnull().sum().sum()}")
    print(f"Duplicate rows: {df.duplicated().sum()}")

# Check order date columns
orders = pd.read_csv(
    CLEANED_PATH / "olist_orders_dataset.csv"
)

print("\nORDER DATE DATA TYPES")
print(orders.dtypes)

print("\nVALIDATION COMPLETED!")
