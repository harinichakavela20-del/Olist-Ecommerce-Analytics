

import streamlit as st
import pandas as pd
import psycopg2

st.set_page_config(
    page_title="Olist Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Olist E-Commerce Analytics")
st.caption("Brazilian E-Commerce Business Intelligence Dashboard")

@st.cache_resource
def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="olist_ecommerce",
        user="postgres",
        password=st.secrets["db_password"]
    )

def load_data(query):
    with get_connection() as conn:
        return pd.read_sql_query(query, conn)

try:
    st.info("Connecting to PostgreSQL...")

    revenue = load_data("""
        SELECT
            SUM(oi.price) AS product_revenue,
            SUM(oi.freight_value) AS shipping_revenue,
            COUNT(DISTINCT o.order_id) AS total_orders
        FROM orders o
        JOIN order_items oi ON o.order_id = oi.order_id
        WHERE o.order_status = 'delivered'
    """)

    customers = load_data("""
        SELECT COUNT(DISTINCT customer_unique_id) AS total_customers
        FROM customers
    """)

    categories = load_data("""
        SELECT
            COALESCE(pct.product_category_name_english, 'Unknown') AS category,
            ROUND(SUM(oi.price)::numeric, 2) AS revenue
        FROM order_items oi
        JOIN orders o ON oi.order_id = o.order_id
        JOIN products p ON oi.product_id = p.product_id
        LEFT JOIN product_category_translation pct
            ON p.product_category_name = pct.product_category_name
        WHERE o.order_status = 'delivered'
        GROUP BY 1
        ORDER BY revenue DESC
        LIMIT 10
    """)

    monthly = load_data("""
        SELECT
            TO_CHAR(DATE_TRUNC('month', order_purchase_timestamp), 'YYYY-MM') AS month,
            COUNT(*) AS total_orders
        FROM orders
        WHERE order_status = 'delivered'
        GROUP BY DATE_TRUNC('month', order_purchase_timestamp)
        ORDER BY DATE_TRUNC('month', order_purchase_timestamp)
    """)

    st.success("Connected to PostgreSQL successfully!")

    st.subheader("Business Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Product Revenue", f"R$ {revenue.iloc[0]['product_revenue']:,.2f}")
    c2.metric("Shipping Revenue", f"R$ {revenue.iloc[0]['shipping_revenue']:,.2f}")
    c3.metric("Delivered Orders", f"{int(revenue.iloc[0]['total_orders']):,}")
    c4.metric("Customers", f"{int(customers.iloc[0]['total_customers']):,}")

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Monthly Order Trends")
        st.line_chart(monthly.set_index("month")["total_orders"])

    with right:
        st.subheader("Top 10 Product Categories")
        st.bar_chart(categories.set_index("category")["revenue"])

    st.subheader("Category Revenue Details")
    st.dataframe(categories, use_container_width=True)

except Exception as e:
    st.error("Dashboard could not load its data.")
    st.exception(e)
