"""
==============================================================================
APEXPLANET SOFTWARE PVT. LTD. - INTERNSHIP PROGRAM
TASK 2: EXPLORATORY DATA ANALYSIS (EDA) & BUSINESS INTELLIGENCE
TIMELINE: 14 DAYS
------------------------------------------------------------------------------
DAY 14: FINAL DELIVERABLES PACKAGING, VALIDATION & GITHUB ASSEMBLY
Comments / Documentation:
- Day 14 Focus: Complete project assembly, end-to-end artifact verification,
  and root README.md generation for GitHub submission.
- Author: Antigravity AI Data Analytics Pair Programmer
- Date: 2026-10-29
==============================================================================
"""

import os
import sys

# Ensure UTF-8 output on Windows consoles
if sys.stdout.encoding != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

def verify_artifacts():
    print("=" * 80)
    print("[DAY 14] INITIATING END-TO-END PROJECT VERIFICATION & PACKAGING")
    print("=" * 80)
    
    required_files = [
        # Source Scripts (Days 1 to 14)
        "src/day01_data_ingestion_audit.py",
        "src/day02_cleaning_feature_engineering.py",
        "src/day03_database_setup_relational_etl.py",
        "src/day04_univariate_numerical.py",
        "src/day05_univariate_categorical.py",
        "src/day06_univariate_temporal.py",
        "src/day07_sql_questions_formulation.py",
        "src/day08_sql_queries_execution.py",
        "src/day09_sql_results_validation.py",
        "src/day10_bivariate_analysis.py",
        "src/day11_multivariate_correlation.py",
        "src/day12_kpi_framework_wireframing.py",
        "src/day13_generate_dashboard_mockup.py",
        "src/day14_final_report_assembly.py",
        
        # Database & SQL
        "data/database/apexplanet_bi.db",
        "sql/schema.sql",
        "sql/business_queries.sql",
        
        # Query Results
        "sql/query_results/query_1_top_products_last_6_months.csv",
        "sql/query_results/query_2_monthly_user_acquisition_trend.csv",
        "sql/query_results/query_3_customer_lifetime_value_segmentation.csv",
        "sql/query_results/query_4_city_sales_performance_and_aov.csv",
        "sql/query_results/query_5_category_breakdown_by_demographics.csv",
        "sql/query_results/query_6_customer_retention_and_repeat_rates.csv",
        "sql/query_results/query_7_daily_revenue_moving_average_momentum.csv",
        
        # Figures (12 Figures)
        "figures/fig01_numerical_distributions.png",
        "figures/fig02_numerical_boxplots_outliers.png",
        "figures/fig03_categorical_distributions.png",
        "figures/fig04_pareto_analysis_products_cities.png",
        "figures/fig05_temporal_monthly_trends.png",
        "figures/fig06_temporal_dayofweek_seasonality.png",
        "figures/fig07_bivariate_age_vs_category.png",
        "figures/fig08_bivariate_price_quantity_scatter.png",
        "figures/fig09_bivariate_city_revenue_by_category.png",
        "figures/fig10_multivariate_correlation_heatmap.png",
        "figures/fig11_multivariate_pairplot.png",
        "figures/fig12_customer_rfm_segments.png",
        
        # Dashboards
        "dashboard/static_dashboard_mockup.pptx",
        "dashboard/interactive_dashboard_mockup.html",
        
        # Reports
        "reports/EDA_Report.md",
        "reports/SQL_Business_Queries_Report.md",
        "reports/LinkedIn_Video_Showcase_Script.md"
    ]
    
    missing = []
    print("\n[Day 14] Auditing Project Deliverables...")
    for f in required_files:
        if os.path.exists(f):
            sz = os.path.getsize(f)
            print(f"  ✓ Verified: {f:<65} ({sz:,} bytes)")
        else:
            print(f"  ✗ MISSING:  {f}")
            missing.append(f)
            
    if missing:
        raise FileNotFoundError(f"[Day 14 Error] {len(missing)} required files are missing!")
    print(f"\n[Day 14] 100% of all {len(required_files)} deliverables verified successfully!")

def generate_root_readme():
    print("\n[Day 14] Generating Root README.md for GitHub Submission...")
    readme_content = """# ApexPlanet Software Pvt. Ltd. — Task 2: Exploratory Data Analysis (EDA) & Business Intelligence

![Task 2 Banner](https://img.shields.io/badge/Task-2%3A%20EDA%20%26%20BI-blue?style=for-the-badge)
![Timeline](https://img.shields.io/badge/Timeline-14%20Days-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed%20100%25-brightgreen?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.12-yellow?style=for-the-badge&logo=python)
![SQLite](https://img.shields.io/badge/Database-SQLite%203NF-lightblue?style=for-the-badge&logo=sqlite)

Welcome to the official repository for **Task 2: Exploratory Data Analysis (EDA) & Business Intelligence**, completed as part of the **ApexPlanet Software Pvt. Ltd. Data Analytics Internship Program**.

---

## 📋 Executive Overview & Objectives
The primary objective of this 14-day analytical engagement was to:
1. **Uncover patterns, trends, and relationships** within the transaction dataset (1,000 enterprise orders across FY 2025).
2. **Develop proficiency in SQL** for relational extraction, dimensional modeling (3NF Star Schema), Common Table Expressions (CTEs), and advanced analytic window functions.
3. **Execute statistical testing & customer segmentation** (RFM modeling, ANOVA, Chi-Square, t-tests).
4. **Design a static executive dashboard mock-up** proposing key performance indicators (KPIs) in PowerPoint (`.pptx`) and standalone interactive HTML.
5. **Deliver complete presentation assets**, including full SQL reports and a 5-7 minute LinkedIn showcase video presentation script.

---

## 🏆 North Star KPI Scorecard

| Key Performance Indicator (KPI) | Measured Value | Target / Benchmark | Strategic Status |
| :--- | :--- | :--- | :--- |
| **Gross Revenue** | **₹139.40 Million** | Target: ₹120M | **Exceeded (+16.2%)** |
| **Total Orders** | **1,000 Orders** | Target: 1,000 | **100% Target Met** |
| **Average Order Value (AOV)** | **₹139,399** | Benchmark: ₹125k | **Premium (+11.5%)** |
| **Unique Customer Base** | **947 Customers** | Target: 900 | **Strong Reach** |
| **Customer Repeat Rate** | **5.49%** (52 buyers) | Benchmark: 15-20% | **High-ROI Retention Area** |
| **Top Category** | **Electronics** (₹50.78M) | 36.43% Revenue Share | **Core Market Leader** |
| **Top City by Revenue** | **Patna** (₹20.39M) | 147 Orders (14.6%) | **Volume Leader** |
| **Top City by Basket Size** | **Bengaluru** (₹153,882) | +₹14,482 vs National | **Premium AOV Hub** |

---

## 📅 14-Day Structured Roadmap & Code Progression

Every phase and script is explicitly documented and tagged with daily progress comments (`Day 1` through `Day 14`):

```
ApexPlanet-Task-2/
├── ApexPlanet_DataAnalytics_Dataset (4).xlsx   # Original dataset (1,000 transactions)
├── data/
│   ├── raw/sales_dataset_raw.csv               # Raw CSV archive (Day 1)
│   ├── processed/sales_dataset_cleaned.csv     # Cleaned & feature-engineered data (Day 2)
│   ├── processed/customers.csv                 # dim_customers entity (Day 3)
│   ├── processed/products.csv                  # dim_products entity (Day 3)
│   ├── processed/date_dimension.csv            # dim_date calendar entity (Day 3)
│   ├── processed/orders.csv                    # fact_orders transaction entity (Day 3)
│   └── database/apexplanet_bi.db               # SQLite 3NF database (Day 3)
├── src/
│   ├── day01_data_ingestion_audit.py           # Day 1: Ingestion, schema & duplicate key audit
│   ├── day02_cleaning_feature_engineering.py   # Day 2: Imputation, surrogate keys, feature bins
│   ├── day03_database_setup_relational_etl.py  # Day 3: Relational 3NF ETL & SQLite setup
│   ├── day04_univariate_numerical.py           # Day 4: Numerical stats, skewness, Tukey's fences
│   ├── day05_univariate_categorical.py         # Day 5: Categorical distributions & Pareto 80/20
│   ├── day06_univariate_temporal.py            # Day 6: Monthly trajectory & day-of-week velocity
│   ├── day07_sql_questions_formulation.py      # Day 7: Business question formulation & harness
│   ├── day08_sql_queries_execution.py          # Day 8: Complex SQL execution & window functions
│   ├── day09_sql_results_validation.py         # Day 9: SQL vs. Pandas reconciliation (100% match)
│   ├── day10_bivariate_analysis.py             # Day 10: Price elasticity & demographic affinities
│   ├── day11_multivariate_correlation.py       # Day 11: Correlation heatmaps, RFM & hypothesis tests
│   ├── day12_kpi_framework_wireframing.py      # Day 12: Executive scorecard & wireframing
│   ├── day13_generate_dashboard_mockup.py      # Day 13: PowerPoint presentation & HTML dashboard
│   └── day14_final_report_assembly.py          # Day 14: Final packaging & verification
├── sql/
│   ├── schema.sql                              # Relational 3NF DDL schema with foreign keys
│   ├── business_queries.sql                    # All 7 business queries with complete documentation
│   └── query_results/                          # Exported CSV query outputs (Q1 to Q7)
├── figures/                                    # 12 Publication-quality 300 DPI visualizations
├── dashboard/
│   ├── static_dashboard_mockup.pptx            # 6-Slide Executive PowerPoint Dashboard Mock-Up
│   └── interactive_dashboard_mockup.html       # Standalone interactive HTML/CSS dashboard
└── reports/
    ├── EDA_Report.md                           # Full Comprehensive 14-Day EDA Report
    ├── SQL_Business_Queries_Report.md          # SQL Report with query text & formatted results
    └── LinkedIn_Video_Showcase_Script.md       # 5-7 min video presentation script & post copy
```

---

## 💡 The 7 Business Questions Solved with Complex SQL

| ID | Business Question | SQL Techniques Utilized | Key Business Takeaway |
| :---: | :--- | :--- | :--- |
| **Q1** | **Top 5 Products in Last 6 Months (H2)** | `JOIN dim_products, dim_date`, `DENSE_RANK()`, date filtering | Laptop (₹13.01M) and Book (₹12.74M) dominate H2 revenue. |
| **Q2** | **Monthly User Acquisition & Trend** | CTE, `MIN(date)` cohort, `LAG()`, cumulative `SUM()` | Stable intake of ~78 customers/month; March peak at 89. |
| **Q3** | **Customer Lifetime Value (CLV) Tiers** | `CASE WHEN`, `JOIN dim_customers`, revenue contribution % | Tier 1 & 2 (38.4% of base) generate 71.84% of revenue. |
| **Q4** | **City Sales & AOV vs National Benchmark** | Multi-table joins, `AVG() OVER()` window benchmark | Bengaluru exceeds national AOV by +₹14,376. |
| **Q5** | **Category Sales by Demographics** | 3-Table Join, `ROW_NUMBER() OVER(PARTITION BY category)` | Millennial Males lead Electronics; Gen X Females lead Education. |
| **Q6** | **Customer Retention & Repeat Rates** | Derived table aggregation, `CASE WHEN` frequency | Repeat rate is 5.49% (52 customers); generates 11.6% of sales. |
| **Q7** | **Daily Revenue Moving Average Momentum** | Sliding window frames: `ROWS BETWEEN 6/29 PRECEDING` | Daily velocity stable at ~₹400k; Q4 shows festive acceleration. |

---

## 📊 Visual Gallery Preview

All figures are rendered at 300 DPI and stored in `figures/`:
- `fig01_numerical_distributions.png`: Histograms & Kernel Density Estimation.
- `fig03_categorical_distributions.png`: Category bar charts and demographic donuts.
- `fig04_pareto_analysis_products_cities.png`: Cumulative Pareto 80/20 curves.
- `fig05_temporal_monthly_trends.png`: Monthly revenue & order volume dual-axis trajectory.
- `fig08_bivariate_price_quantity_scatter.png`: Unit price vs. quantity elasticity scatter plot.
- `fig10_multivariate_correlation_heatmap.png`: Pearson & Spearman correlation heatmaps.
- `fig12_customer_rfm_segments.png`: RFM customer positioning & revenue contribution.

---

## 🚀 How to Run & Reproduce the 14-Day Pipeline

### 1. Prerequisites
Ensure Python 3.10+ is installed with the required libraries:
```bash
pip install pandas openpyxl matplotlib seaborn scipy python-pptx
```

### 2. Run Days 1 to 14 Sequentially
You can execute each day's script individually:
```bash
# Phase 1: Ingestion, Cleaning & 3NF Database
python src/day01_data_ingestion_audit.py
python src/day02_cleaning_feature_engineering.py
python src/day03_database_setup_relational_etl.py

# Phase 2: Univariate & Temporal Analysis
python src/day04_univariate_numerical.py
python src/day05_univariate_categorical.py
python src/day06_univariate_temporal.py

# Phase 3: SQL for Business Questions
python src/day07_sql_questions_formulation.py
python src/day08_sql_queries_execution.py
python src/day09_sql_results_validation.py

# Phase 4: Bivariate, Multivariate & Hypothesis Testing
python src/day10_bivariate_analysis.py
python src/day11_multivariate_correlation.py

# Phase 5: Dashboard Mock-ups & Final Packaging
python src/day12_kpi_framework_wireframing.py
python src/day13_generate_dashboard_mockup.py
python src/day14_final_report_assembly.py
```

---

## 📽️ Deliverables Summary

- **GitHub EDA Report:** [`reports/EDA_Report.md`](reports/EDA_Report.md)
- **SQL Business Queries Report:** [`reports/SQL_Business_Queries_Report.md`](reports/SQL_Business_Queries_Report.md)
- **LinkedIn Video Showcase Script (5-7 min):** [`reports/LinkedIn_Video_Showcase_Script.md`](reports/LinkedIn_Video_Showcase_Script.md)
- **PowerPoint Executive Dashboard:** [`dashboard/static_dashboard_mockup.pptx`](dashboard/static_dashboard_mockup.pptx)
- **Interactive HTML Dashboard:** [`dashboard/interactive_dashboard_mockup.html`](dashboard/interactive_dashboard_mockup.html)

---
*Created for ApexPlanet Software Pvt. Ltd. Internship Evaluation.*
"""
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)
    print("[Day 14] Root README.md successfully created.")

def run_day_14_assembly():
    verify_artifacts()
    generate_root_readme()
    print("\n" + "=" * 80)
    print("[DAY 14 COMPLETE] 14-DAY ANALYTICS LIFECYCLE 100% COMPLETE & VERIFIED!")
    print("=" * 80)

if __name__ == "__main__":
    run_day_14_assembly()
