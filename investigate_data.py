import pandas as pd
from pathlib import Path

# Get project directory
BASE_PATH = Path(__file__).resolve().parent

# 1. Geolocation analysis
geo = pd.read_csv(BASE_PATH / "olist_geolocation_dataset.csv")

print("\n--- GEOLOCATION ANALYSIS ---")
print("Total records:", len(geo))
print("Exact duplicate records:", geo.duplicated().sum())
print("Unique ZIP codes:", geo["geolocation_zip_code_prefix"].nunique())
print("Duplicate ZIP code records:",
      geo.duplicated(subset=["geolocation_zip_code_prefix"]).sum())

# 2. Orders analysis
orders = pd.read_csv(BASE_PATH / "olist_orders_dataset.csv")

print("\n--- ORDERS ANALYSIS ---")
print("Order status distribution:")
print(orders["order_status"].value_counts())

print("\nMissing delivery dates by order status:")
print(orders.groupby("order_status")[
    ["order_approved_at",
     "order_delivered_carrier_date",
     "order_delivered_customer_date"]
].apply(lambda x: x.isnull().sum()))

# 3. Products analysis
products = pd.read_csv(BASE_PATH / "olist_products_dataset.csv")

print("\n--- PRODUCTS ANALYSIS ---")
print("Products with missing categories:",
      products["product_category_name"].isnull().sum())

print("Products with missing dimensions:")
print(products[[
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]].isnull().sum())

print("\nINVESTIGATION COMPLETED")
