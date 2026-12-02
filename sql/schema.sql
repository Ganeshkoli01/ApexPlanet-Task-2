-- ==============================================================================
-- APEXPLANET SOFTWARE PVT. LTD. - INTERNSHIP PROGRAM
-- TASK 2: EXPLORATORY DATA ANALYSIS (EDA) & BUSINESS INTELLIGENCE
-- TIMELINE: 14 DAYS
-- ------------------------------------------------------------------------------
-- DAY 3: RELATIONAL DATABASE SCHEMA DEFINITION (3NF / STAR SCHEMA)
-- Comments / Documentation:
-- - Day 3 Focus: Data Definition Language (DDL) for 3NF normalized relational schema.
-- - Enables multi-table joins: Customers, Products, Date Dimension, and Fact Orders.
-- - Author: Antigravity AI Data Analytics Pair Programmer
-- - Date: 2026-10-29
-- ==============================================================================

-- Day 3: Drop existing tables if re-initializing
DROP TABLE IF EXISTS fact_orders;
DROP TABLE IF EXISTS dim_customers;
DROP TABLE IF EXISTS dim_products;
DROP TABLE IF EXISTS dim_date;
DROP TABLE IF EXISTS sales_flat;

-- Day 3: Dimension Table 1 - Customers
CREATE TABLE dim_customers (
    customer_id VARCHAR(20) PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    gender VARCHAR(10) NOT NULL,
    age INTEGER,
    age_group VARCHAR(30),
    city VARCHAR(50)
);

-- Day 3: Dimension Table 2 - Products
CREATE TABLE dim_products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name VARCHAR(100) NOT NULL UNIQUE,
    category VARCHAR(50) NOT NULL
);

-- Day 3: Dimension Table 3 - Date Dimension
CREATE TABLE dim_date (
    date_key VARCHAR(10) PRIMARY KEY, -- Format: YYYY-MM-DD
    full_date DATE NOT NULL,
    year INTEGER NOT NULL,
    month INTEGER NOT NULL,
    month_name VARCHAR(15) NOT NULL,
    quarter VARCHAR(5) NOT NULL,
    day_of_week INTEGER NOT NULL,
    day_name VARCHAR(15) NOT NULL,
    is_weekend INTEGER NOT NULL
);

-- Day 3: Fact Table - Orders
CREATE TABLE fact_orders (
    order_key VARCHAR(20) PRIMARY KEY,
    order_id VARCHAR(20) NOT NULL,
    date_key VARCHAR(10) NOT NULL,
    customer_id VARCHAR(20) NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price DECIMAL(12, 2) NOT NULL CHECK (unit_price >= 0),
    total_sales DECIMAL(14, 2) NOT NULL CHECK (total_sales >= 0),
    delivery_city VARCHAR(50),
    FOREIGN KEY (date_key) REFERENCES dim_date(date_key),
    FOREIGN KEY (customer_id) REFERENCES dim_customers(customer_id),
    FOREIGN KEY (product_id) REFERENCES dim_products(product_id)
);

-- Day 3: Create Enterprise Indexes for Query Optimization
CREATE INDEX idx_orders_customer ON fact_orders(customer_id);
CREATE INDEX idx_orders_product ON fact_orders(product_id);
CREATE INDEX idx_orders_date ON fact_orders(date_key);
CREATE INDEX idx_orders_city ON fact_orders(delivery_city);
CREATE INDEX idx_date_year_month ON dim_date(year, month);
