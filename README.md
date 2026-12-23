# Olist E-Commerce Analytics

An end-to-end data analytics project using Python, PostgreSQL and SQL to explore Brazilian e-commerce data and generate business insights.

## Project Overview

This project analyses the Olist Brazilian E-Commerce Public Dataset to understand customer purchasing behaviour, seller performance, revenue trends, payment methods, product categories, reviews and delivery performance.

## Technologies Used

- Python
- Pandas
- NumPy
- PostgreSQL
- SQL
- Matplotlib
- Seaborn
- Git and GitHub

## Project Workflow

1. Dataset inspection
2. Data quality assessment
3. Data cleaning using Python and Pandas
4. Data transformation and validation
5. PostgreSQL database setup and data loading
6. SQL data quality and integrity checks
7. Business analysis using SQL
8. Power BI dashboard development (planned)

## Database Tables

The database contains nine tables:

- customers
- geolocation
- orders
- order_items
- order_payments
- order_reviews
- products
- sellers
- product_category_translation

## SQL Business Analysis

Completed analyses:

1. Order status distribution
2. Monthly order trends
3. Monthly revenue analysis
4. Product category performance
5. Revenue by customer state
6. Payment method analysis
7. Review score distribution
8. Delivery performance
9. Delivery time versus customer satisfaction
10. Repeat customer analysis
11. Seller performance
12. Seller revenue contribution
13. Highest-spending customers
14. Customer value segmentation

## Key Business Insights

- Delivered product and shipping revenue totalled approximately R$15.42 million.
- Health & Beauty was the highest-revenue product category.
- São Paulo generated the highest customer-state product revenue.
- Credit cards accounted for approximately 78.6% of delivered-order payment value.
- Approximately 91.89% of eligible delivered orders arrived on time or early.
- On-time orders had an average review score of 4.29, compared with 2.57 for late orders.
- Approximately 3.12% of unique customers made repeat purchases.
- The top 10 sellers contributed approximately 13.29% of delivered product revenue.

All revenue figures are in Brazilian Real (BRL).

## Data Quality

- Inspected missing values and duplicate records.
- Removed exact duplicate geolocation records.
- Handled missing product categories and review comments.
- Validated date and numerical transformations.
- Checked primary keys and foreign-key relationships.
- Investigated unusual payment values and timestamp inconsistencies.
- Preserved unexplained records rather than deleting them without evidence.

## Project Status

- [x] Dataset inspection
- [x] Data quality assessment
- [x] Python data cleaning
- [x] Data transformation
- [x] Data validation
- [x] PostgreSQL database setup
- [x] SQL data quality checks
- [x] SQL business analysis
- [ ] Power BI dashboard
- [ ] ETL automation
- [ ] Final documentation

## Dataset

Olist Brazilian E-Commerce Public Dataset.

Original and processed CSV files are excluded from this repository.

## Future Improvements

- Develop an interactive Power BI dashboard.
- Build a reusable ETL pipeline.
- Create analytical data models.
- Automate data validation and refresh processes.

## Author

Data Analytics and Data Engineering Portfolio Project.
