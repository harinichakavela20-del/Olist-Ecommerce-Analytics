import pandas as pd
import glob
import os

# Get project directory
BASE_PATH = os.path.dirname(os.path.abspath(__file__))

# Find original CSV files
csv_files = glob.glob(os.path.join(BASE_PATH, "*.csv"))

for file in csv_files:
    filename = os.path.basename(file)

    # Read reviews using compatible encoding
    if filename == "olist_order_reviews_dataset.csv":
        df = pd.read_csv(file, encoding="latin1")
    else:
        df = pd.read_csv(file)

    print("\n" + "=" * 65)
    print("FILE:", filename)
    print("Total rows:", len(df))
    print("Total columns:", len(df.columns))
    print("Duplicate rows:", df.duplicated().sum())
    print("Missing values:")

    missing = df.isnull().sum()
    print(missing[missing > 0] if missing.sum() > 0 else "No missing values")

print("\nDATA QUALITY CHECK COMPLETED")
