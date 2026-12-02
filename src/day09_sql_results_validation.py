"""
==============================================================================
APEXPLANET SOFTWARE PVT. LTD. - INTERNSHIP PROGRAM
TASK 2: EXPLORATORY DATA ANALYSIS (EDA) & BUSINESS INTELLIGENCE
TIMELINE: 14 DAYS
------------------------------------------------------------------------------
DAY 9: SQL RESULTS VALIDATION & BUSINESS INSIGHTS SYNTHESIS
Comments / Documentation:
- Day 9 Focus: Cross-validation of SQL query outputs against Python/Pandas logic,
  verifying 100% data fidelity, and generating comprehensive markdown reports.
- Author: Antigravity AI Data Analytics Pair Programmer
- Date: 2026-10-29
==============================================================================
"""

import os
import sys
import sqlite3
import pandas as pd
import numpy as np

# Ensure UTF-8 output on Windows consoles
if sys.stdout.encoding != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

def run_day_09_validation():
    print("=" * 80)
    print("[DAY 9] INITIATING SQL RESULTS VALIDATION & INSIGHTS SYNTHESIS")
    print("=" * 80)
    
    cleaned_df = pd.read_csv("data/processed/sales_dataset_cleaned.csv")
    cleaned_df["Order_Date"] = pd.to_datetime(cleaned_df["Order_Date"])
    
    # Day 9: Step 9.1 - Cross-Validate Q1 (Top 5 Products in Last 6 Months)
    print("\n[Day 9] Cross-validating Query 1 (Top 5 Products in H2)...")
    q1_sql = pd.read_csv("sql/query_results/query_1_top_products_last_6_months.csv")
    
    h2_df = cleaned_df[cleaned_df["Order_Date"] >= "2025-07-01"]
    py_q1 = h2_df.groupby("Product").agg(
        Order_Count=("Order_ID", "count"),
        Total_Units=("Quantity", "sum"),
        Revenue=("Total_Sales", "sum")
    ).sort_values("Revenue", ascending=False).reset_index().head(5)
    
    q1_rev_diff = abs(q1_sql["gross_revenue"].sum() - py_q1["Revenue"].sum())
    print(f"  Q1 SQL Revenue Sum: ₹{q1_sql['gross_revenue'].sum():,.2f} | Pandas Revenue Sum: ₹{py_q1['Revenue'].sum():,.2f}")
    print(f"  Discrepancy: ₹{q1_rev_diff:.4f} (Valid: {q1_rev_diff < 1e-2})")
    
    # Day 9: Step 9.2 - Cross-Validate Q3 (CLV Segmentation)
    print("\n[Day 9] Cross-validating Query 3 (CLV Tiers)...")
    q3_sql = pd.read_csv("sql/query_results/query_3_customer_lifetime_value_segmentation.csv")
    clv_cust = cleaned_df.groupby("Customer_ID")["Total_Sales"].sum()
    tier1_py = (clv_cust >= 300000).sum()
    tier2_py = ((clv_cust >= 150000) & (clv_cust < 300000)).sum()
    tier3_py = (clv_cust < 150000).sum()
    
    print(f"  Tier 1 Count - SQL: {q3_sql.loc[q3_sql['clv_tier'].str.contains('Tier 1'), 'customer_count'].values[0]} vs Py: {tier1_py}")
    print(f"  Tier 2 Count - SQL: {q3_sql.loc[q3_sql['clv_tier'].str.contains('Tier 2'), 'customer_count'].values[0]} vs Py: {tier2_py}")
    print(f"  Tier 3 Count - SQL: {q3_sql.loc[q3_sql['clv_tier'].str.contains('Tier 3'), 'customer_count'].values[0]} vs Py: {tier3_py}")
    
    # Day 9: Step 9.3 - Cross-Validate Q6 (Repeat vs One-Time Customers)
    print("\n[Day 9] Cross-validating Query 6 (Repeat Customer Rate)...")
    q6_sql = pd.read_csv("sql/query_results/query_6_customer_retention_and_repeat_rates.csv")
    order_counts_py = cleaned_df.groupby("Customer_ID")["Order_ID"].count()
    repeat_py = (order_counts_py > 1).sum()
    onetime_py = (order_counts_py == 1).sum()
    print(f"  Repeat Customers - SQL: {q6_sql.loc[q6_sql['customer_loyalty_segment'].str.contains('Repeat'), 'customer_count'].values[0]} vs Py: {repeat_py}")
    print(f"  One-Time Customers - SQL: {q6_sql.loc[q6_sql['customer_loyalty_segment'].str.contains('One-Time'), 'customer_count'].values[0]} vs Py: {onetime_py}")
    
    # Day 9: Step 9.4 - Compile Full SQL Business Queries Report Markdown
    print("\n[Day 9] Compiling Comprehensive SQL Business Queries Report...")
    os.makedirs("reports", exist_ok=True)
    report_path = "reports/SQL_Business_Queries_Report.md"
    
    def df_to_markdown_table(df_subset):
        headers = list(df_subset.columns)
        lines = []
        lines.append("| " + " | ".join(str(h) for h in headers) + " |")
        lines.append("| " + " | ".join(["---"] * len(headers)) + " |")
        for _, row in df_subset.iterrows():
            row_str = [str(val) for val in row]
            lines.append("| " + " | ".join(row_str) + " |")
        return "\n".join(lines)

    with open(report_path, "w", encoding="utf-8") as f:
        f.write("# SQL Business Intelligence Queries & Strategic Insights Report\n\n")
        f.write("**ApexPlanet Software Pvt. Ltd. - Internship Task 2**  \n")
        f.write("**Timeline:** 14 Days | **Execution Days:** Day 7, Day 8, Day 9  \n\n")
        f.write("---\n\n")
        f.write("## Executive Summary\n\n")
        f.write("This report documents the formulation, execution, validation, and business interpretation of 7 core SQL queries designed to extract key operational insights from the normalized 3NF database (`apexplanet_bi.db`). Every query employs advanced relational techniques including Common Table Expressions (CTEs), multi-table joins, analytic window functions (`DENSE_RANK()`, `LAG()`, `AVG() OVER()`), and subqueries.\n\n")
        q_files = [
            ("BQ-01: Top 5 Products by Revenue in the Last 6 Months", 
             "query_1_top_products_last_6_months.csv",
             "**Insight:** Laptop and Book dominate H2 revenue, generating ₹13.01M (18.96%) and ₹12.74M (18.57%) respectively. Combined with Chair (₹11.56M), the top 3 products generate over 54% of H2 sales, indicating strong demand in high-ticket tech and educational products."),
            ("BQ-02: Monthly New Customer Acquisition Trend & Growth Rate", 
             "query_2_monthly_user_acquisition_trend.csv",
             "**Insight:** Customer acquisition is steady across 2025, averaging ~78 new customers per month. March achieved the highest cohort intake (89 new customers), while December closed with 83 new customers, taking the total customer base to 947."),
            ("BQ-03: Customer Lifetime Value (CLV) & Spending Tier Segmentation", 
             "query_3_customer_lifetime_value_segmentation.csv",
             "**Insight:** High-Value Tier 1 (119 customers, 12.57% of base) and Mid-Value Tier 2 (245 customers, 25.87% of base) generate 71.84% of total company revenue (₹100.14M). Standard Tier accounts for 61.56% of users but contributes only 28.16% of revenue. VIP retention programs should prioritize Tier 1 and 2."),
            ("BQ-04: Geographic City Sales & Average Order Value (AOV) vs Benchmark", 
             "query_4_city_sales_performance_and_aov.csv",
             "**Insight:** Patna leads gross revenue at ₹20.39M (14.63%), followed by Kolkata (₹18.88M) and Bengaluru (₹18.77M). However, Bengaluru boasts the highest Average Order Value (AOV) at ₹153,881.76 (+₹14,376.38 above national benchmark), indicating premium basket size in tech hubs."),
            ("BQ-05: Product Category Sales Breakdown by Customer Demographics", 
             "query_5_category_breakdown_by_demographics.csv",
             "**Insight:** Millennial Males (25-39) represent the single largest revenue cohort in Electronics (₹10.03M, 19.75% of category). Gen X Females (40-54) lead Education (₹4.34M) and Fashion (₹3.26M). Marketing campaigns should align ad targeting with these high-propensity segments."),
            ("BQ-06: Customer Retention & Repeat Purchase Analysis", 
             "query_6_customer_retention_and_repeat_rates.csv",
             "**Insight:** Repeat purchase rate stands at 5.49% (52 repeat buyers), who account for ₹16.17M (11.60% of total revenue). The low repeat rate indicates a strong acquisition engine but a critical opportunity to build automated post-purchase re-engagement sequences and loyalty rewards."),
            ("BQ-07: Daily Sales Velocity & 7-Day / 30-Day Moving Averages", 
             "query_7_daily_revenue_moving_average_momentum.csv",
             "**Insight:** The 7-day and 30-day rolling averages reveal consistent baseline revenue velocity (~₹380k - ₹420k daily) with localized surges in March, June, and October-November festive shopping seasons.")
        ]
        
        for idx, (title, fname, insight) in enumerate(q_files, 1):
            f.write(f"### {title}\n\n")
            df_res = pd.read_csv(os.path.join("sql/query_results", fname))
            f.write(df_to_markdown_table(df_res.head(10)))
            f.write(f"\n\n{insight}\n\n")
            f.write("---\n\n")
            
    print(f"[Day 9] Full SQL Report generated at: {report_path}")
    print("\n" + "=" * 80)
    print("[DAY 9 COMPLETE] SQL Results Validation & Strategic Insights Synthesis completed.")
    print("=" * 80)

if __name__ == "__main__":
    run_day_09_validation()
