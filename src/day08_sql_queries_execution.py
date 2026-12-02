"""
==============================================================================
APEXPLANET SOFTWARE PVT. LTD. - INTERNSHIP PROGRAM
TASK 2: EXPLORATORY DATA ANALYSIS (EDA) & BUSINESS INTELLIGENCE
TIMELINE: 14 DAYS
------------------------------------------------------------------------------
DAY 8: SQL QUERIES EXECUTION & EXPORT PIPELINE
Comments / Documentation:
- Day 8 Focus: Parse and execute all 7 complex SQL queries against SQLite database,
  measure execution performance, print formatted tabular outputs, and export CSVs.
- Author: Antigravity AI Data Analytics Pair Programmer
- Date: 2026-10-29
==============================================================================
"""

import os
import sys
import time
import sqlite3
import pandas as pd

# Ensure UTF-8 output on Windows consoles
if sys.stdout.encoding != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

def run_day_08_sql():
    print("=" * 80)
    print("[DAY 8] INITIATING SQL QUERIES EXECUTION & EXPORT PIPELINE")
    print("=" * 80)
    
    db_path = "data/database/apexplanet_bi.db"
    conn = sqlite3.connect(db_path)
    
    os.makedirs("sql/query_results", exist_ok=True)
    
    queries = {
        "Q1_Top_Products_Last_6_Months": {
            "file": "query_1_top_products_last_6_months.csv",
            "title": "Top 5 Products by Revenue in Last 6 Months",
            "sql": """
            WITH Last6MonthsSales AS (
                SELECT 
                    p.product_id,
                    p.product_name,
                    p.category,
                    COUNT(o.order_key) AS order_count,
                    SUM(o.quantity) AS total_units_sold,
                    SUM(o.total_sales) AS gross_revenue
                FROM fact_orders o
                JOIN dim_products p ON o.product_id = p.product_id
                JOIN dim_date d ON o.date_key = d.date_key
                WHERE d.full_date >= '2025-07-01'
                GROUP BY p.product_id, p.product_name, p.category
            ),
            RankedProducts AS (
                SELECT 
                    product_name,
                    category,
                    order_count,
                    total_units_sold,
                    ROUND(gross_revenue, 2) AS gross_revenue,
                    ROUND(gross_revenue * 100.0 / SUM(gross_revenue) OVER(), 2) AS revenue_share_pct,
                    DENSE_RANK() OVER (ORDER BY gross_revenue DESC) AS revenue_rank
                FROM Last6MonthsSales
            )
            SELECT revenue_rank, product_name, category, order_count, total_units_sold, gross_revenue, revenue_share_pct
            FROM RankedProducts
            WHERE revenue_rank <= 5
            ORDER BY revenue_rank;
            """
        },
        "Q2_Monthly_User_Acquisition_Trend": {
            "file": "query_2_monthly_user_acquisition_trend.csv",
            "title": "Monthly User Acquisition Trend & Growth Rate",
            "sql": """
            WITH FirstPurchases AS (
                SELECT 
                    customer_id,
                    MIN(date_key) AS first_order_date,
                    strftime('%Y-%m', MIN(date_key)) AS cohort_month
                FROM fact_orders
                GROUP BY customer_id
            ),
            MonthlyAcquisitions AS (
                SELECT 
                    cohort_month,
                    COUNT(customer_id) AS new_customers
                FROM FirstPurchases
                GROUP BY cohort_month
            ),
            AcquisitionMetrics AS (
                SELECT 
                    cohort_month,
                    new_customers,
                    SUM(new_customers) OVER (ORDER BY cohort_month) AS cumulative_customers,
                    LAG(new_customers, 1) OVER (ORDER BY cohort_month) AS prev_month_customers
                FROM MonthlyAcquisitions
            )
            SELECT 
                cohort_month,
                new_customers,
                cumulative_customers,
                COALESCE(ROUND(((new_customers - prev_month_customers) * 100.0 / prev_month_customers), 2), 0.0) AS mom_acquisition_growth_pct
            FROM AcquisitionMetrics
            ORDER BY cohort_month;
            """
        },
        "Q3_Customer_Lifetime_Value_Segmentation": {
            "file": "query_3_customer_lifetime_value_segmentation.csv",
            "title": "Customer Lifetime Value (CLV) & Spending Tier Segmentation",
            "sql": """
            WITH CustomerTotals AS (
                SELECT 
                    c.customer_id,
                    c.customer_name,
                    c.gender,
                    c.city,
                    COUNT(o.order_key) AS total_orders,
                    SUM(o.quantity) AS total_units,
                    SUM(o.total_sales) AS lifetime_value
                FROM dim_customers c
                JOIN fact_orders o ON c.customer_id = o.customer_id
                GROUP BY c.customer_id, c.customer_name, c.gender, c.city
            ),
            SegmentedCustomers AS (
                SELECT 
                    customer_id,
                    customer_name,
                    lifetime_value,
                    CASE 
                        WHEN lifetime_value >= 300000 THEN 'Tier 1: High Value (>= 300k)'
                        WHEN lifetime_value >= 150000 THEN 'Tier 2: Mid Value (150k - 300k)'
                        ELSE 'Tier 3: Standard (< 150k)'
                    END AS clv_tier
                FROM CustomerTotals
            )
            SELECT 
                clv_tier,
                COUNT(customer_id) AS customer_count,
                ROUND(COUNT(customer_id) * 100.0 / (SELECT COUNT(*) FROM SegmentedCustomers), 2) AS customer_share_pct,
                ROUND(AVG(lifetime_value), 2) AS avg_clv_per_customer,
                ROUND(SUM(lifetime_value), 2) AS total_tier_revenue,
                ROUND(SUM(lifetime_value) * 100.0 / (SELECT SUM(total_sales) FROM fact_orders), 2) AS revenue_contribution_pct
            FROM SegmentedCustomers
            GROUP BY clv_tier
            ORDER BY total_tier_revenue DESC;
            """
        },
        "Q4_City_Sales_Performance_and_AOV": {
            "file": "query_4_city_sales_performance_and_aov.csv",
            "title": "Geographic City Sales & Average Order Value (AOV) vs National Benchmark",
            "sql": """
            WITH CityMetrics AS (
                SELECT 
                    o.delivery_city AS city,
                    COUNT(o.order_key) AS total_orders,
                    COUNT(DISTINCT o.customer_id) AS unique_customers,
                    SUM(o.quantity) AS total_units,
                    SUM(o.total_sales) AS gross_revenue,
                    AVG(o.total_sales) AS avg_order_value
                FROM fact_orders o
                GROUP BY o.delivery_city
            )
            SELECT 
                city,
                total_orders,
                unique_customers,
                total_units,
                ROUND(gross_revenue, 2) AS gross_revenue,
                ROUND(gross_revenue * 100.0 / SUM(gross_revenue) OVER(), 2) AS revenue_share_pct,
                ROUND(avg_order_value, 2) AS avg_order_value,
                ROUND(AVG(avg_order_value) OVER(), 2) AS benchmark_national_aov,
                ROUND(avg_order_value - AVG(avg_order_value) OVER(), 2) AS aov_variance_vs_national
            FROM CityMetrics
            ORDER BY gross_revenue DESC;
            """
        },
        "Q5_Category_Breakdown_by_Demographics": {
            "file": "query_5_category_breakdown_by_demographics.csv",
            "title": "Category Sales Breakdown by Customer Demographics",
            "sql": """
            WITH DemographicCategorySales AS (
                SELECT 
                    p.category,
                    c.gender,
                    c.age_group,
                    COUNT(o.order_key) AS order_count,
                    SUM(o.total_sales) AS category_revenue
                FROM fact_orders o
                JOIN dim_products p ON o.product_id = p.product_id
                JOIN dim_customers c ON o.customer_id = c.customer_id
                GROUP BY p.category, c.gender, c.age_group
            ),
            RankedDemographics AS (
                SELECT 
                    category,
                    gender,
                    age_group,
                    order_count,
                    ROUND(category_revenue, 2) AS category_revenue,
                    ROUND(category_revenue * 100.0 / SUM(category_revenue) OVER(PARTITION BY category), 2) AS demographic_share_within_category_pct,
                    ROW_NUMBER() OVER(PARTITION BY category ORDER BY category_revenue DESC) AS demographic_rank
                FROM DemographicCategorySales
            )
            SELECT 
                category,
                gender,
                age_group,
                order_count,
                category_revenue,
                demographic_share_within_category_pct,
                demographic_rank
            FROM RankedDemographics
            WHERE demographic_rank <= 2
            ORDER BY category, demographic_rank;
            """
        },
        "Q6_Customer_Retention_and_Repeat_Rates": {
            "file": "query_6_customer_retention_and_repeat_rates.csv",
            "title": "Customer Retention & Repeat Purchase Analysis",
            "sql": """
            SELECT 
                CASE 
                    WHEN order_count > 1 THEN 'Repeat Buyer (2+ Orders)' 
                    ELSE 'One-Time Buyer (1 Order)' 
                END AS customer_loyalty_segment,
                COUNT(*) AS customer_count,
                ROUND(COUNT(*) * 100.0 / (SELECT COUNT(DISTINCT customer_id) FROM fact_orders), 2) AS customer_pct,
                ROUND(AVG(order_count), 2) AS avg_orders_per_customer,
                ROUND(SUM(total_customer_spend), 2) AS total_revenue_generated,
                ROUND(SUM(total_customer_spend) * 100.0 / (SELECT SUM(total_sales) FROM fact_orders), 2) AS revenue_share_pct
            FROM (
                SELECT 
                    customer_id,
                    COUNT(order_key) AS order_count,
                    SUM(total_sales) AS total_customer_spend
                FROM fact_orders
                GROUP BY customer_id
            )
            GROUP BY customer_loyalty_segment
            ORDER BY total_revenue_generated DESC;
            """
        },
        "Q7_Daily_Revenue_Moving_Average_Momentum": {
            "file": "query_7_daily_revenue_moving_average_momentum.csv",
            "title": "Daily Sales Velocity & 7-Day / 30-Day Moving Averages",
            "sql": """
            WITH DailyAggregates AS (
                SELECT 
                    d.full_date,
                    COUNT(o.order_key) AS daily_order_count,
                    COALESCE(SUM(o.quantity), 0) AS daily_units_sold,
                    COALESCE(SUM(o.total_sales), 0.0) AS daily_revenue
                FROM dim_date d
                LEFT JOIN fact_orders o ON d.date_key = o.date_key
                GROUP BY d.full_date
            )
            SELECT 
                full_date,
                daily_order_count,
                daily_units_sold,
                ROUND(daily_revenue, 2) AS daily_revenue,
                ROUND(AVG(daily_revenue) OVER (
                    ORDER BY full_date 
                    ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
                ), 2) AS rolling_7day_avg_revenue,
                ROUND(AVG(daily_revenue) OVER (
                    ORDER BY full_date 
                    ROWS BETWEEN 29 PRECEDING AND CURRENT ROW
                ), 2) AS rolling_30day_avg_revenue
            FROM DailyAggregates
            ORDER BY full_date;
            """
        }
    }
    
    execution_summary = []
    
    for q_key, q_info in queries.items():
        print(f"\n[Day 8] Executing: {q_info['title']}...")
        start_t = time.perf_counter()
        res_df = pd.read_sql_query(q_info["sql"], conn)
        elapsed_ms = (time.perf_counter() - start_t) * 1000
        
        out_csv = os.path.join("sql/query_results", q_info["file"])
        res_df.to_csv(out_csv, index=False)
        
        print(f"  Execution Time: {elapsed_ms:.2f} ms | Rows Returned: {len(res_df)}")
        print(res_df.head(5).to_string(index=False))
        print(f"  Saved to: {out_csv}")
        
        execution_summary.append({
            "Query": q_key,
            "Title": q_info["title"],
            "Rows": len(res_df),
            "Execution_Time_ms": round(elapsed_ms, 2),
            "Output_File": out_csv
        })
        
    conn.close()
    
    exec_summary_df = pd.DataFrame(execution_summary)
    exec_summary_df.to_csv("reports/day08_sql_execution_metrics.csv", index=False)
    
    print("\n" + "=" * 80)
    print("[DAY 8 COMPLETE] All 7 SQL Business Queries Executed & Results Exported.")
    print("=" * 80)

if __name__ == "__main__":
    run_day_08_sql()
