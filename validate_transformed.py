import pandas as pd
import os
import glob

BASE_PATH = os.path.dirname(os.path.abspath(__file__))
folder = os.path.join(BASE_PATH, "transformed_data")

for file in glob.glob(os.path.join(folder, "*.csv")):

    filename = os.path.basename(file)
    df = pd.read_csv(file)

    print("\n" + "=" * 60)
    print("DATASET:", filename)
    print("Rows:", len(df))
    print("Columns:", len(df.columns))

    print("\nColumn data types:")
    print(df.dtypes)

    print("\nMissing values:", df.isnull().sum().sum())

print("\nTRANSFORMATION VALIDATION COMPLETED")
