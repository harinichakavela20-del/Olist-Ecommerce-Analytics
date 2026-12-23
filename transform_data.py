import pandas as pd
import os
import glob

# Get project directory
BASE_PATH = os.path.dirname(os.path.abspath(__file__))

input_folder = os.path.join(BASE_PATH, "cleaned_data")
output_folder = os.path.join(BASE_PATH, "transformed_data")

os.makedirs(output_folder, exist_ok=True)

date_columns = {
    "olist_orders_dataset.csv": [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ],
    "olist_order_items_dataset.csv": [
        "shipping_limit_date"
    ],
    "olist_order_reviews_dataset.csv": [
        "review_creation_date",
        "review_answer_timestamp"
    ]
}

numeric_columns = {
    "olist_order_items_dataset.csv": [
        "order_item_id", "price", "freight_value"
    ],
    "olist_order_payments_dataset.csv": [
        "payment_sequential", "payment_installments", "payment_value"
    ],
    "olist_products_dataset.csv": [
        "product_name_lenght",
        "product_description_lenght",
        "product_photos_qty",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"
    ],
    "olist_geolocation_dataset.csv": [
        "geolocation_lat", "geolocation_lng"
    ]
}

# Process cleaned CSV files
for file in glob.glob(os.path.join(input_folder, "*.csv")):

    filename = os.path.basename(file)
    df = pd.read_csv(file)

    print("\nProcessing:", filename)

    # Convert date columns
    for col in date_columns.get(filename, []):

        original_values = df[col].notna().sum()
        converted = pd.to_datetime(df[col], errors="coerce")
        invalid = original_values - converted.notna().sum()

        df[col] = converted

        print(f"{col}: converted; invalid non-null dates = {invalid}")

    # Convert numerical columns
    for col in numeric_columns.get(filename, []):

        original_values = df[col].notna().sum()
        converted = pd.to_numeric(df[col], errors="coerce")
        invalid = original_values - converted.notna().sum()

        df[col] = converted

        print(f"{col}: converted; invalid non-null numbers = {invalid}")

    output_path = os.path.join(output_folder, filename)
    df.to_csv(output_path, index=False)

    print("Saved:", output_path)

print("\nALL DATA TRANSFORMATIONS COMPLETED")
