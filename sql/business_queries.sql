-- ==============================================================================
-- APEXPLANET SOFTWARE PVT. LTD. - INTERNSHIP PROGRAM
-- TASK 2: EXPLORATORY DATA ANALYSIS (EDA) & BUSINESS INTELLIGENCE
-- TIMELINE: 14 DAYS
-- ------------------------------------------------------------------------------
-- DAY 8: BUSINESS QUESTIONS - COMPLEX SQL QUERIES WITH MULTI-TABLE JOINS
-- Comments / Documentation:
-- - Day 8 Focus: Production-grade SQL queries answering 7 core business questions.
-- - Utilizes CTEs, Window Functions, Aggregate Filtering, and 3NF Multi-table Joins.
-- - Author: Antigravity AI Data Analytics Pair Programmer
-- - Date: 2026-10-29
-- ==============================================================================

-- ==============================================================================
-- QUESTION 1: Top 5 Products by Revenue in the Last 6 Months
-- Business Intent: Identify highest grossing product lines during H2 to optimize inventory & supply chain.
-- Techniques: Multi-table JOIN (fact_orders, dim_products, dim_date), Date Filtering, DENSE_RANK()
-- ==============================================================================
-- [Day 8] Query 1 Execution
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
SELECT 
    revenue_rank, 
    product_name, 
    category, 
    order_count, 
    total_units_sold, 
    gross_revenue, 
    revenue_share_pct
FROM RankedProducts
WHERE revenue_rank <= 5
ORDER BY revenue_rank;


-- ==============================================================================
-- QUESTION 2: Monthly User Acquisition Trend & Growth Rate
-- Business Intent: Measure marketing funnel efficacy and customer base expansion over time.
-- Techniques: CTE, First Order Cohort (MIN), LAG() Window Function, Cumulative SUM() OVER()
-- ==============================================================================
-- [Day 8] Query 2 Execution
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


-- ==============================================================================
-- QUESTION 3: Customer Lifetime Value (CLV) & Spending Tier Segmentation
-- Business Intent: Classify customers into High, Mid, and Standard value tiers to guide loyalty campaigns.
-- Techniques: JOIN (dim_customers, fact_orders), CASE WHEN segmentation, Revenue Contribution %
-- ==============================================================================
-- [Day 8] Query 3 Execution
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


-- ==============================================================================
-- QUESTION 4: Geographic City Sales & Average Order Value (AOV) vs Benchmark
-- Business Intent: Evaluate regional sales penetration and detect high-ticket geographic clusters.
-- Techniques: fact_orders & dim_customers JOIN, AOV calculation, AVG() OVER() window benchmark
-- ==============================================================================
-- [Day 8] Query 4 Execution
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


-- ==============================================================================
-- QUESTION 5: Product Category Sales Breakdown by Customer Demographics
-- Business Intent: Map demographic preferences to inform targeted marketing and merchandising.
-- Techniques: 3-Table JOIN (orders, products, customers), ROW_NUMBER() OVER(PARTITION BY category)
-- ==============================================================================
-- [Day 8] Query 5 Execution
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


-- ==============================================================================
-- QUESTION 6: Customer Retention & Repeat Purchase Rate
-- Business Intent: Determine customer loyalty health, retention rate, and revenue contribution of repeat buyers.
-- Techniques: Aggregation subquery, CASE WHEN order_count > 1, Customer & Revenue Share %
-- ==============================================================================
-- [Day 8] Query 6 Execution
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


-- ==============================================================================
-- QUESTION 7: Daily Sales Velocity & 7-Day / 30-Day Rolling Moving Averages
-- Business Intent: De-noise daily revenue fluctuations to observe true business momentum and seasonality.
-- Techniques: Date dimension LEFT JOIN, Sliding Window Frame ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
-- ==============================================================================
-- [Day 8] Query 7 Execution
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
