import pandas as pd
import os
import glob

BASE_PATH = os.path.dirname(os.path.abspath(__file__))
folder = os.path.join(BASE_PATH, "cleaned_data")

for file in glob.glob(os.path.join(folder, "*.csv")):

    filename = os.path.basename(file)

    if filename == "olist_order_reviews_dataset.csv":
        df = pd.read_csv(file, encoding="latin1")
    else:
        df = pd.read_csv(file)

    print("\n" + "=" * 60)
    print("DATASET:", filename)
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Exact duplicates:", df.duplicated().sum())
    print("Missing values:", df.isnull().sum().sum())

    if filename == "olist_products_dataset.csv":
        print("\nRemaining product missing values:")
        print(df.isnull().sum()[df.isnull().sum() > 0])

print("\nCLEANED DATA VALIDATION COMPLETED")
