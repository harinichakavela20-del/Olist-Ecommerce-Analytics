import pandas as pd
import os
import glob

# Get project directory
BASE_PATH = os.path.dirname(os.path.abspath(__file__))

# Create output folder
output_folder = os.path.join(BASE_PATH, "cleaned_data")
os.makedirs(output_folder, exist_ok=True)

# Find original CSV files in project directory
input_files = glob.glob(os.path.join(BASE_PATH, "*.csv"))

# Process all CSV files
for file in input_files:

    filename = os.path.basename(file)

    # Read reviews using compatible encoding
    if filename == "olist_order_reviews_dataset.csv":
        df = pd.read_csv(file, encoding="latin1")
    else:
        df = pd.read_csv(file)

    original_rows = len(df)

    # Remove only exact duplicate rows from geolocation
    if filename == "olist_geolocation_dataset.csv":
        df = df.drop_duplicates()

    # Handle missing product categories
    if filename == "olist_products_dataset.csv":
        df["product_category_name"] = (
            df["product_category_name"].fillna("unknown")
        )

    # Preserve missing review comments as empty strings
    if filename == "olist_order_reviews_dataset.csv":
        df["review_comment_title"] = (
            df["review_comment_title"].fillna("")
        )
        df["review_comment_message"] = (
            df["review_comment_message"].fillna("")
        )

    # Save cleaned dataset separately
    output_path = os.path.join(output_folder, filename)
    df.to_csv(output_path, index=False)

    print("\nDataset:", filename)
    print("Original rows:", original_rows)
    print("Cleaned rows:", len(df))
    print("Rows removed:", original_rows - len(df))
    print("Saved:", output_path)

print("\nALL DATASETS PROCESSED SUCCESSFULLY")
