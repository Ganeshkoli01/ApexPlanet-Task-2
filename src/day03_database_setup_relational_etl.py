"""
==============================================================================
APEXPLANET SOFTWARE PVT. LTD. - INTERNSHIP PROGRAM
TASK 2: EXPLORATORY DATA ANALYSIS (EDA) & BUSINESS INTELLIGENCE
TIMELINE: 14 DAYS
------------------------------------------------------------------------------
DAY 3: RELATIONAL DATABASE ETL & 3NF NORMALIZATION
Comments / Documentation:
- Day 3 Focus: Extract cleaned dataset, transform into 3NF relational models,
  load into SQLite database (apexplanet_bi.db), and verify relational integrity.
- Author: Antigravity AI Data Analytics Pair Programmer
- Date: 2026-10-29
==============================================================================
"""

import os
import sqlite3
import pandas as pd

def run_day_03_database_etl():
    print("=" * 80)
    print("[DAY 3] INITIATING RELATIONAL DATABASE ETL & 3NF NORMALIZATION")
    print("=" * 80)
    
    # Day 3: Step 3.1 - Load cleaned dataset
    cleaned_path = "data/processed/sales_dataset_cleaned.csv"
    if not os.path.exists(cleaned_path):
        raise FileNotFoundError(f"[Day 3 Error] Cleaned dataset not found at {cleaned_path}")
    
    df = pd.read_csv(cleaned_path)
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    print(f"[Day 3] Successfully loaded {len(df)} records from cleaned dataset.")
    
    # Day 3: Step 3.2 - Initialize SQLite Database & Execute DDL
    os.makedirs("data/database", exist_ok=True)
    db_path = "data/database/apexplanet_bi.db"
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    with open("sql/schema.sql", "r") as f:
        schema_sql = f.read()
    
    cursor.executescript(schema_sql)
    print(f"[Day 3] SQLite schema created in: {db_path}")
    
    # Day 3: Step 3.3 - Populate Dimension 1: dim_customers
    # We resolve customer attributes by grouping by Customer_ID
    print("[Day 3] Building dim_customers...")
    dim_cust = df.groupby("Customer_ID").agg({
        "Customer_Name": "first",
        "Gender": "first",
        "Age": "median",
        "Age_Group": "first",
        "City": "first"
    }).reset_index()
    dim_cust["Age"] = dim_cust["Age"].round().astype(int)
    dim_cust.to_sql("dim_customers", conn, if_exists="append", index=False)
    dim_cust.to_csv("data/processed/customers.csv", index=False)
    print(f"[Day 3] dim_customers populated with {len(dim_cust)} unique customers.")
    
    # Day 3: Step 3.4 - Populate Dimension 2: dim_products
    print("[Day 3] Building dim_products...")
    unique_products = df[["Product", "Category"]].drop_duplicates().sort_values("Product").reset_index(drop=True)
    unique_products["product_id"] = range(1, len(unique_products) + 1)
    unique_products.rename(columns={"Product": "product_name", "Category": "category"}, inplace=True)
    dim_prod = unique_products[["product_id", "product_name", "category"]]
    dim_prod.to_sql("dim_products", conn, if_exists="append", index=False)
    dim_prod.to_csv("data/processed/products.csv", index=False)
    print(f"[Day 3] dim_products populated with {len(dim_prod)} products.")
    
    # Day 3: Step 3.5 - Populate Dimension 3: dim_date
    print("[Day 3] Building dim_date...")
    dates = pd.date_range(start=df["Order_Date"].min(), end=df["Order_Date"].max(), freq="D")
    dim_date = pd.DataFrame({
        "date_key": dates.strftime("%Y-%m-%d"),
        "full_date": dates.strftime("%Y-%m-%d"),
        "year": dates.year,
        "month": dates.month,
        "month_name": dates.strftime("%b"),
        "quarter": "Q" + dates.quarter.astype(str),
        "day_of_week": dates.dayofweek,
        "day_name": dates.strftime("%A"),
        "is_weekend": dates.dayofweek.isin([5, 6]).astype(int)
    })
    dim_date.to_sql("dim_date", conn, if_exists="append", index=False)
    dim_date.to_csv("data/processed/date_dimension.csv", index=False)
    print(f"[Day 3] dim_date populated with {len(dim_date)} calendar dates.")
    
    # Day 3: Step 3.6 - Populate Fact Table: fact_orders
    print("[Day 3] Building fact_orders with foreign keys...")
    prod_map = dict(zip(dim_prod["product_name"], dim_prod["product_id"]))
    
    fact_orders = pd.DataFrame({
        "order_key": df["Order_Key"],
        "order_id": df["Order_ID"],
        "date_key": df["Order_Date"].dt.strftime("%Y-%m-%d"),
        "customer_id": df["Customer_ID"],
        "product_id": df["Product"].map(prod_map),
        "quantity": df["Quantity"],
        "unit_price": df["Unit_Price"],
        "total_sales": df["Total_Sales"],
        "delivery_city": df["City"]
    })
    fact_orders.to_sql("fact_orders", conn, if_exists="append", index=False)
    fact_orders.to_csv("data/processed/orders.csv", index=False)
    print(f"[Day 3] fact_orders populated with {len(fact_orders)} order transactions.")
    
    # Day 3: Step 3.7 - Store Flat Table for benchmark comparison
    df.to_sql("sales_flat", conn, if_exists="replace", index=False)
    print("[Day 3] Flattened table 'sales_flat' created for direct SQL benchmarks.")
    
    # Day 3: Step 3.8 - Validate Relational Integrity with test join
    test_query = """
    SELECT 
        o.order_key,
        c.customer_name,
        p.product_name,
        p.category,
        d.month_name,
        o.quantity,
        o.unit_price,
        o.total_sales
    FROM fact_orders o
    JOIN dim_customers c ON o.customer_id = c.customer_id
    JOIN dim_products p ON o.product_id = p.product_id
    JOIN dim_date d ON o.date_key = d.date_key
    LIMIT 3;
    """
    sample_join = pd.read_sql_query(test_query, conn)
    print("\n[Day 3] Relational 4-Table Join Verification:")
    print(sample_join.to_string(index=False))
    
    conn.close()
    print("\n" + "=" * 80)
    print("[DAY 3 COMPLETE] Relational Database ETL & 3NF Normalization completed.")
    print("=" * 80)

if __name__ == "__main__":
    run_day_03_database_etl()
