# SQL Business Intelligence Queries & Strategic Insights Report

**ApexPlanet Software Pvt. Ltd. - Internship Task 2**  
**Timeline:** 14 Days | **Execution Days:** Day 7, Day 8, Day 9  

---

## Executive Summary

This report documents the formulation, execution, validation, and business interpretation of 7 core SQL queries designed to extract key operational insights from the normalized 3NF database (`apexplanet_bi.db`). Every query employs advanced relational techniques including Common Table Expressions (CTEs), multi-table joins, analytic window functions (`DENSE_RANK()`, `LAG()`, `AVG() OVER()`), and subqueries.

### BQ-01: Top 5 Products by Revenue in the Last 6 Months

| revenue_rank | product_name | category | order_count | total_units_sold | gross_revenue | revenue_share_pct |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Laptop | Electronics | 88 | 501 | 13009494.74 | 18.96 |
| 2 | Book | Education | 92 | 542 | 12739832.53 | 18.57 |
| 3 | Chair | Furniture | 87 | 467 | 11560952.45 | 16.85 |
| 4 | Shoes | Fashion | 81 | 453 | 11149392.03 | 16.25 |
| 5 | Rice | Grocery | 75 | 394 | 10215563.97 | 14.89 |

**Insight:** Laptop and Book dominate H2 revenue, generating ₹13.01M (18.96%) and ₹12.74M (18.57%) respectively. Combined with Chair (₹11.56M), the top 3 products generate over 54% of H2 sales, indicating strong demand in high-ticket tech and educational products.

---

### BQ-02: Monthly New Customer Acquisition Trend & Growth Rate

| cohort_month | new_customers | cumulative_customers | mom_acquisition_growth_pct |
| --- | --- | --- | --- |
| 2025-01 | 76 | 76 | 0.0 |
| 2025-02 | 85 | 161 | 11.84 |
| 2025-03 | 89 | 250 | 4.71 |
| 2025-04 | 77 | 327 | -13.48 |
| 2025-05 | 83 | 410 | 7.79 |
| 2025-06 | 79 | 489 | -4.82 |
| 2025-07 | 80 | 569 | 1.27 |
| 2025-08 | 70 | 639 | -12.5 |
| 2025-09 | 72 | 711 | 2.86 |
| 2025-10 | 76 | 787 | 5.56 |

**Insight:** Customer acquisition is steady across 2025, averaging ~78 new customers per month. March achieved the highest cohort intake (89 new customers), while December closed with 83 new customers, taking the total customer base to 947.

---

### BQ-03: Customer Lifetime Value (CLV) & Spending Tier Segmentation

| clv_tier | customer_count | customer_share_pct | avg_clv_per_customer | total_tier_revenue | revenue_contribution_pct |
| --- | --- | --- | --- | --- | --- |
| Tier 2: Mid Value (150k - 300k) | 245 | 25.87 | 216390.4 | 53015647.4 | 38.03 |
| Tier 1: High Value (>= 300k) | 119 | 12.57 | 396043.83 | 47129215.18 | 33.81 |
| Tier 3: Standard (< 150k) | 583 | 61.56 | 67332.04 | 39254577.07 | 28.16 |

**Insight:** High-Value Tier 1 (119 customers, 12.57% of base) and Mid-Value Tier 2 (245 customers, 25.87% of base) generate 71.84% of total company revenue (₹100.14M). Standard Tier accounts for 61.56% of users but contributes only 28.16% of revenue. VIP retention programs should prioritize Tier 1 and 2.

---

### BQ-04: Geographic City Sales & Average Order Value (AOV) vs Benchmark

| city | total_orders | unique_customers | total_units | gross_revenue | revenue_share_pct | avg_order_value | benchmark_national_aov | aov_variance_vs_national |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Patna | 147 | 145 | 808 | 20388503.83 | 14.63 | 138697.3 | 139505.37 | -808.07 |
| Kolkata | 133 | 132 | 748 | 18884349.57 | 13.55 | 141987.59 | 139505.37 | 2482.22 |
| Bengaluru | 122 | 120 | 670 | 18773574.32 | 13.47 | 153881.76 | 139505.37 | 14376.38 |
| Mumbai | 131 | 130 | 707 | 18757050.17 | 13.46 | 143183.59 | 139505.37 | 3678.22 |
| Hyderabad | 125 | 125 | 669 | 17166766.87 | 12.31 | 137334.13 | 139505.37 | -2171.24 |
| Delhi | 125 | 124 | 662 | 16097079.0 | 11.55 | 128776.63 | 139505.37 | -10728.74 |
| Gaya | 118 | 117 | 619 | 14818939.99 | 10.63 | 125584.24 | 139505.37 | -13921.14 |
| Pune | 99 | 99 | 552 | 14513175.9 | 10.41 | 146597.74 | 139505.37 | 7092.36 |

**Insight:** Patna leads gross revenue at ₹20.39M (14.63%), followed by Kolkata (₹18.88M) and Bengaluru (₹18.77M). However, Bengaluru boasts the highest Average Order Value (AOV) at ₹153,881.76 (+₹14,376.38 above national benchmark), indicating premium basket size in tech hubs.

---

### BQ-05: Product Category Sales Breakdown by Customer Demographics

| category | gender | age_group | order_count | category_revenue | demographic_share_within_category_pct | demographic_rank |
| --- | --- | --- | --- | --- | --- | --- |
| Education | Female | 40-54 (Gen X) | 31 | 4340906.69 | 17.34 | 1 |
| Education | Male | 40-54 (Gen X) | 23 | 4185007.45 | 16.72 | 2 |
| Electronics | Male | 25-39 (Millennial) | 62 | 10027344.99 | 19.75 | 1 |
| Electronics | Male | 40-54 (Gen X) | 66 | 8149196.21 | 16.05 | 2 |
| Fashion | Female | 40-54 (Gen X) | 27 | 3258504.29 | 16.43 | 1 |
| Fashion | Male | 25-39 (Millennial) | 25 | 3175463.3 | 16.01 | 2 |
| Furniture | Male | 25-39 (Millennial) | 25 | 3674831.34 | 17.08 | 1 |
| Furniture | Female | Under 25 (Gen Z) | 12 | 2876771.1 | 13.37 | 2 |
| Grocery | Male | 40-54 (Gen X) | 29 | 4993765.82 | 22.46 | 1 |
| Grocery | Male | 25-39 (Millennial) | 29 | 4411463.14 | 19.84 | 2 |

**Insight:** Millennial Males (25-39) represent the single largest revenue cohort in Electronics (₹10.03M, 19.75% of category). Gen X Females (40-54) lead Education (₹4.34M) and Fashion (₹3.26M). Marketing campaigns should align ad targeting with these high-propensity segments.

---

### BQ-06: Customer Retention & Repeat Purchase Analysis

| customer_loyalty_segment | customer_count | customer_pct | avg_orders_per_customer | total_revenue_generated | revenue_share_pct |
| --- | --- | --- | --- | --- | --- |
| One-Time Buyer (1 Order) | 895 | 94.51 | 1.0 | 123225638.11 | 88.4 |
| Repeat Buyer (2+ Orders) | 52 | 5.49 | 2.02 | 16173801.54 | 11.6 |

**Insight:** Repeat purchase rate stands at 5.49% (52 repeat buyers), who account for ₹16.17M (11.60% of total revenue). The low repeat rate indicates a strong acquisition engine but a critical opportunity to build automated post-purchase re-engagement sequences and loyalty rewards.

---

### BQ-07: Daily Sales Velocity & 7-Day / 30-Day Moving Averages

| full_date | daily_order_count | daily_units_sold | daily_revenue | rolling_7day_avg_revenue | rolling_30day_avg_revenue |
| --- | --- | --- | --- | --- | --- |
| 2025-01-01 | 1 | 2 | 23787.6 | 23787.6 | 23787.6 |
| 2025-01-02 | 0 | 0 | 0.0 | 11893.8 | 11893.8 |
| 2025-01-03 | 0 | 0 | 0.0 | 7929.2 | 7929.2 |
| 2025-01-04 | 3 | 9 | 307641.35 | 82857.24 | 82857.24 |
| 2025-01-05 | 2 | 6 | 194749.86 | 105235.76 | 105235.76 |
| 2025-01-06 | 3 | 21 | 721080.92 | 207876.62 | 207876.62 |
| 2025-01-07 | 3 | 17 | 591822.16 | 262725.98 | 262725.98 |
| 2025-01-08 | 1 | 2 | 72852.1 | 269735.2 | 238991.75 |
| 2025-01-09 | 7 | 23 | 539901.84 | 346864.03 | 272426.2 |
| 2025-01-10 | 4 | 20 | 625004.75 | 436150.43 | 307684.06 |

**Insight:** The 7-day and 30-day rolling averages reveal consistent baseline revenue velocity (~₹380k - ₹420k daily) with localized surges in March, June, and October-November festive shopping seasons.

---

