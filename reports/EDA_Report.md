# Exploratory Data Analysis (EDA) & Business Intelligence Report

**ApexPlanet Software Pvt. Ltd. — Data Analytics Internship Program**  
**Task 2: Exploratory Data Analysis (EDA) & Business Intelligence**  
**Project Timeline:** 14 Days  
**Dataset:** `ApexPlanet_DataAnalytics_Dataset (4).xlsx` (1,000 Transactions | FY 2025)  
**Author:** Data Analytics Intern / AI Pair Programmer  
**Date:** October 2026  

---

## Executive Summary

This report presents an end-to-end Exploratory Data Analysis (EDA) and Business Intelligence (BI) investigation of the ApexPlanet transaction dataset. Structured as a systematic 14-day analytics lifecycle, the project progresses from data ingestion and relational normalization (3NF) to univariate, bivariate, multivariate statistical modeling, advanced SQL business question solving, executive KPI scorecarding, and static dashboard mock-up generation.

### Primary North Star KPIs
- **Gross Revenue:** ₹139,399,439.65 (~₹139.40 Million)
- **Total Order Volume:** 1,000 Transactions
- **Average Order Value (AOV):** ₹139,399.44
- **Active Customer Base:** 947 Unique Customers
- **Customer Repeat Rate:** 5.49% (52 Repeat Buyers driving ₹16.17M in revenue)
- **Leading Category:** Electronics (₹50.78M Revenue, 36.43% market share)
- **Leading Geographic Hub:** Patna (₹20.39M Revenue, 147 transactions)
- **Highest Basket Value Hub:** Bengaluru (₹153,881.76 AOV, +₹14,376 above national benchmark)

---

## 14-Day Execution Lifecycle Overview

| Day | Focus Area | Key Objectives & Deliverables | Status |
| :--- | :--- | :--- | :--- |
| **Day 1** | Ingestion & Quality Audit | Raw data loading, schema inspection, missing value and duplicate key audit | **Completed** |
| **Day 2** | Cleaning & Feature Engineering | Historical customer imputation, date casting, surrogate keys, temporal/demographic bins | **Completed** |
| **Day 3** | 3NF Relational Database ETL | Star/Snowflake schema design, SQLite database (`apexplanet_bi.db`), dimension CSVs | **Completed** |
| **Day 4** | Univariate Numerical Analysis | Parametric/non-parametric statistics, skewness, kurtosis, Tukey's fences, distribution plots | **Completed** |
| **Day 5** | Categorical Univariate Analysis | Frequency counts, demographic donuts, Pareto 80/20 contribution curves | **Completed** |
| **Day 6** | Temporal & Seasonality Analysis | Monthly trajectory, MoM growth rates, day-of-week sales velocity, weekend comparison | **Completed** |
| **Day 7** | SQL Questions Formulation | Formulating 7 core enterprise business questions and query templates | **Completed** |
| **Day 8** | Complex SQL Execution | Authoring and executing CTEs, multi-table joins, analytic window functions, result CSVs | **Completed** |
| **Day 9** | SQL Validation & Insights | Reconciling SQL against Pandas logic (100% match), compiling SQL report | **Completed** |
| **Day 10** | Bivariate Analysis | Age vs. category affinity, price-quantity elasticity scatter, city revenue mix | **Completed** |
| **Day 11** | Multivariate & RFM Clustering | Correlation heatmaps, pairplots, RFM segmentation, hypothesis testing (ANOVA, Chi-Sq) | **Completed** |
| **Day 12** | KPI Scorecard & Wireframing | Formalizing executive metric scorecard and visual dashboard architecture | **Completed** |
| **Day 13** | Dashboard Mock-Up Generation | Programmatic 16:9 PowerPoint deck (`.pptx`) and interactive static HTML dashboard | **Completed** |
| **Day 14** | Deliverables Packaging & Script | Complete GitHub documentation, presentation video script, and LinkedIn showcase copy | **Completed** |

---

## Phase 1: Data Ingestion, Quality Audit & Relational Modeling (Days 1–3)

### Day 1: Project Kickoff & Data Quality Audit
- **Dataset Dimensions:** 1,000 observations across 12 raw columns.
- **Missing Value Audit:**
  - `Age`: 20 missing values (2.00%).
  - `City`: 13 missing values (1.30%).
  - All other 10 fields possessed 100% non-null completeness.
- **Key Uniqueness & Integrity Audit:**
  - While 992 unique `Order_ID`s were observed, `ORD100050` appeared 9 times with distinct dates, customers, and product items. This was identified as a synthetic key collision error during generation.
  - Mathematical integrity check: `Quantity * Unit_Price == Total_Sales` verified to within `< 1e-10` tolerance.

### Day 2: Data Cleaning, Imputation & Feature Engineering
- **Imputation Strategy:**
  - Historical customer backfilling: For customers with multiple orders, prior known `City` and `Age` values were propagated.
  - Remaining missing cities were imputed using the modal city (`Patna`).
  - Remaining missing ages were imputed using median age conditioned on `Gender` (Male median: 42, Female median: 41), cast to integer.
- **Key Resolution:** Created a unique surrogate transaction key `Order_Key` (`ORDK_00001` to `ORDK_01000`) while preserving `Order_ID`.
- **Feature Engineering:**
  - `Quarter`, `Month`, `Month_Name`, `Day_of_Week`, `Day_Name`, `Is_Weekend`, `Year_Month`.
  - `Age_Group`: `Under 25 (Gen Z)`, `25-39 (Millennial)`, `40-54 (Gen X)`, `55+ (Boomer/Senior)`.
  - `Order_Value_Tier`: `Low (< ₹50k)`, `Medium (₹50k-₹150k)`, `High (₹150k-₹300k)`, `Premium (> ₹300k)`.

### Day 3: Relational 3NF Database ETL & SQLite Architecture
The flattened transaction table was normalized into a clean 3NF dimensional schema to enable production-grade multi-table SQL joins:
1. `dim_customers`: 947 unique customer entities (`customer_id`, `customer_name`, `gender`, `age`, `age_group`, `city`).
2. `dim_products`: 6 unique product items across 5 categories (`product_id`, `product_name`, `category`).
3. `dim_date`: 366 calendar dates for 2025/early 2026 (`date_key`, `full_date`, `year`, `month`, `quarter`, `day_name`, `is_weekend`).
4. `fact_orders`: 1,000 order transactions linking to dimensions via foreign keys.
- **Database File:** `data/database/apexplanet_bi.db`.

---

## Phase 2: Univariate & Temporal Analysis (Days 4–6)

### Day 4: Descriptive Statistics of Numerical Fields

| Metric | Quantity | Unit Price (₹) | Total Sales (₹) | Customer Age |
| :--- | :--- | :--- | :--- | :--- |
| **Count** | 1,000 | 1,000 | 1,000 | 1,000 |
| **Mean** | 5.44 | 25,486.78 | 139,399.44 | 41.36 |
| **Std Dev** | 2.84 | 14,179.40 | 114,100.05 | 13.69 |
| **Median (Q2)** | 5.00 | 25,398.74 | 108,594.02 | 41.00 |
| **IQR (Q3 - Q1)** | 5.00 | 23,616.66 | 156,656.25 | 23.00 |
| **Min** | 1.00 | 145.78 | 437.34 | 18.00 |
| **Max** | 10.00 | 49,997.53 | 493,677.50 | 65.00 |
| **Skewness** | 0.059 | -0.025 | +0.988 | +0.040 |
| **Kurtosis** | -1.178 | -1.145 | +0.299 | -1.170 |
| **Tukey Outliers** | 0 | 0 | 19 (1.9%) | 0 |

**Statistical Takeaways:**
1. `Quantity`, `Unit_Price`, and `Age` exhibit uniform, symmetric distributions (skewness ~0) spanning their respective theoretical bounds.
2. `Total_Sales` displays moderate positive skew (+0.988), resulting from the multiplicative interaction between high units and high unit prices. 19 transactions exceeded the upper Tukey fence (₹438.7k), reaching up to ₹493.7k.

### Day 5: Categorical Distributions & Pareto Analysis
- **Category Breakdown:**
  - **Electronics:** 354 orders (35.4%) | ₹50.78M Revenue (36.43% share).
  - **Education:** 178 orders (17.8%) | ₹25.03M Revenue (17.96% share).
  - **Grocery:** 153 orders (15.3%) | ₹22.23M Revenue (15.95% share).
  - **Furniture:** 159 orders (15.9%) | ₹21.52M Revenue (15.44% share).
  - **Fashion:** 156 orders (15.6%) | ₹19.84M Revenue (14.23% share).
- **Product Revenue Ranking:**
  - `Laptop`: ₹25.44M (18.25%) | `Mobile`: ₹25.34M (18.17%) | `Book`: ₹25.03M (17.96%) | `Rice`: ₹22.23M (15.95%) | `Chair`: ₹21.52M (15.44%) | `Shoes`: ₹19.84M (14.23%).
- **Geographic Order Distribution:**
  - Patna (147), Kolkata (133), Mumbai (131), Hyderabad (125), Delhi (125), Bengaluru (122), Gaya (118), Pune (99).
- **Demographic Split:**
  - Male: 51.1% (₹72.46M) | Female: 48.9% (₹66.94M).
  - Gen X (40-54): 31.1% | Millennials (25-39): 31.8% | Boomers (55+): 22.4% | Gen Z (<25): 14.7%.
- **Pareto Principle:** The cumulative revenue curve shows that top 4 products generate 70.3% of revenue, and top 5 cities generate 67.5% of sales.

### Day 6: Temporal & Seasonality Insights
- **Monthly Trajectory:**
  - Highest Revenue Month: **March 2025** (₹13.06M, 89 orders).
  - Second Peak: **June 2025** (₹12.91M, 83 orders).
  - Festive Season Surge: **October-November 2025** (₹12.50M and ₹12.63M, with November recording peak AOV of ₹163,995).
  - Peak Transaction Count: **December 2025** (98 orders, ₹12.30M).
- **Day of Week Velocity:**
  - Sales volume is highest on **Wednesdays** (146 orders, ₹21.55M) and **Thursdays** (150 orders, ₹20.51M).
  - Weekday revenue accounts for ₹101.03M (72.48%), averaging ₹141,894 per order, compared to weekend revenue of ₹38.37M (27.52%) with ₹133,233 AOV.

---

## Phase 3: SQL for Business Questions (Days 7–9)

All 7 business questions were executed directly against `data/database/apexplanet_bi.db` using production SQL queries featuring CTEs, 4-table joins, and window functions.

### Query Summary Table

| Question ID | Title | Key SQL Technique | Core Business Finding |
| :--- | :--- | :--- | :--- |
| **BQ-01** | Top 5 Products in H2 | `JOIN dim_products, dim_date`, `DENSE_RANK()` | Laptop (₹13.01M) and Book (₹12.74M) lead H2 sales. |
| **BQ-02** | User Acquisition Trend | CTE, `MIN(date)`, `LAG()`, Cumulative `SUM()` | ~78 new customers/month; March peak (89); Total base 947. |
| **BQ-03** | CLV Segmentation | `CASE WHEN`, `JOIN dim_customers`, Aggregation | Tier 1 & 2 (38.4% of base) generate 71.84% of total revenue. |
| **BQ-04** | City Sales & AOV Benchmark | `AVG() OVER()`, variance against national benchmark | Bengaluru has highest AOV (₹153,882, +₹14,376 vs benchmark). |
| **BQ-05** | Demographics by Category | 3-Table Join, `ROW_NUMBER() OVER(PARTITION)` | Millennial Males dominate Electronics; Gen X Females lead Education. |
| **BQ-06** | Customer Retention Rate | Derived table aggregation, `CASE WHEN` | Repeat rate is 5.49% (52 customers); generates 11.6% of revenue. |
| **BQ-07** | Moving Average Momentum | Sliding Window `ROWS BETWEEN 6/29 PRECEDING` | Daily velocity stable at ~₹400k/day; Q4 shows positive momentum. |

*Full SQL code, execution times (<5ms), and complete result tables are cataloged in `reports/SQL_Business_Queries_Report.md` and `sql/business_queries.sql`.*

---

## Phase 4: Multivariate & Statistical Hypothesis Testing (Days 10–11)

### Day 10: Bivariate Affinities
1. **Age vs. Category:** Average age across all 5 categories is remarkably stable (39.8 to 42.4 years). Education attracts slightly older buyers (mean 42.4 yrs), while Electronics spans the entire age spectrum evenly.
2. **Price-Quantity Elasticity:** Scatter analysis indicates that quantity ordered (1 to 10 units) is relatively price-inelastic across the ₹100 to ₹50,000 unit price spectrum. High-value transactions occur regularly at high unit prices.
3. **Geographic Category Mix:** Every major city exhibits a diversified product mix, with Electronics consistently contributing between 32% and 40% of city gross revenue.

### Day 11: Correlation Heatmaps & Customer RFM Clustering
1. **Correlation Matrix:**
   - Linear correlation between `Quantity` and `Total_Sales`: $r = +0.647$ ($p < 0.001$).
   - Linear correlation between `Unit_Price` and `Total_Sales`: $r = +0.704$ ($p < 0.001$).
   - Correlation between `Age` and spending metrics is near zero ($r = +0.012$), proving demographic inclusivity.
2. **RFM Customer Segmentation:**
   - **Champions & VIPs:** 256 customers (27.0%) | ₹63.26M Revenue | Avg Spend ₹247.1k | Avg Recency 89 days.
   - **High-Value At-Risk:** 223 customers (23.5%) | ₹51.52M Revenue | Avg Spend ₹231.0k | Avg Recency 276 days (require immediate re-engagement).
   - **Recent Active Buyers:** 231 customers (24.4%) | ₹12.43M Revenue | Avg Spend ₹53.8k | Avg Recency 91 days.
   - **Standard / Low Engagement:** 237 customers (25.0%) | ₹12.18M Revenue | Avg Spend ₹51.4k.
3. **Formal Hypothesis Testing:**
   - **One-Way ANOVA (Category vs. Order Value):** $F = 0.7171$, $p = 0.5803$ (Fail to reject $H_0$; basket sizes do not differ significantly by category).
   - **Chi-Square Test (Gender vs. Category):** $\chi^2 = 9.0936$, $p = 0.0588$ (Product category choice is statistically independent of gender at 95% confidence).
   - **Welch's Two-Sample t-Test (Gender vs. Total Sales):** $t = 0.6826$, $p = 0.4950$ (No statistically significant difference in purchasing power between male and female shoppers).

---

## Phase 5: Executive Dashboard Mock-Up & Strategic Recommendations (Days 12–14)

### Static Dashboard Deliverables
1. **PowerPoint Presentation (`dashboard/static_dashboard_mockup.pptx`):**
   - 6-slide executive deck built in 16:9 widescreen format.
   - Branded in ApexPlanet corporate navy/cyan theme.
   - Features North Star KPI cards, embedded 300 DPI visualizations, demographic splits, and action roadmap.
2. **Interactive Static HTML Dashboard (`dashboard/interactive_dashboard_mockup.html`):**
   - Modern glassmorphism UI with responsive grid, hover states, KPI cards, and embedded charts.

### Strategic Recommendations
1. **Build an Automated Re-Engagement Sequence:**
   With 94.5% of customers currently purchasing once, establishing automated email/SMS sequences at Day 30 and Day 60 can lift the repeat rate from 5.49% toward the 15% industry benchmark, unlocking an estimated ₹12M–₹18M in incremental annual revenue.
2. **VIP Concierge Program for High-Value At-Risk Accounts:**
   The 223 "High-Value At-Risk" customers have spent over ₹51.5M but haven't purchased in ~9 months. A dedicated outreach campaign with exclusive loyalty perks can prevent customer churn.
3. **Geographic Fulfillment Optimization:**
   Leverage Patna's order volume leadership and Bengaluru's basket value supremacy by establishing regional inventory micro-hubs, reducing delivery lead times and shipping costs.

---
*Report certified complete as of Day 14 of the ApexPlanet Internship Program.*
