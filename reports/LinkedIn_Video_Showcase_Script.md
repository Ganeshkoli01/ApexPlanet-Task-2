# LinkedIn Video Presentation Script (5-7 Minute Showcase)

**ApexPlanet Software Pvt. Ltd. — Internship Program**  
**Task 2: Exploratory Data Analysis (EDA) & Business Intelligence**  
**Target Video Duration:** 5:00 to 6:30 Minutes (~850 words at natural speaking pace)  
**Deliverable Type:** Video Showcase Script, Screen Recording Guide & LinkedIn Post Copy  
**Author:** Data Analytics Intern / AI Pair Programmer  

---

## Video Production & Screen Recording Guide

### Required Visual Setup Before Recording
1. **Screen 1 (Presentation Slides):** Open `dashboard/static_dashboard_mockup.pptx` in presentation mode (or `dashboard/interactive_dashboard_mockup.html` in browser).
2. **Screen 2 (Code & SQL IDE):** Open VS Code / DB Browser showing `sql/business_queries.sql` and the SQLite database `apexplanet_bi.db`.
3. **Screen 3 (Webcam):** Position in upper-right corner for professional engagement.

---

## Detailed Minute-by-Minute Speaking Script

### Part 1: Introduction & Project Overview (0:00 – 0:45)
**Screen Cue:** *Show Slide 1 of PowerPoint Deck (`Executive Business Intelligence Dashboard - ApexPlanet Software Pvt. Ltd.`) with your webcam active.*

> **Spoken Script:**  
> "Hello everyone! Today, I am excited to walk you through my completion of **Task 2: Exploratory Data Analysis & Business Intelligence** for the **ApexPlanet Software Pvt. Ltd.** Data Analytics Internship Program.  
> 
> Over the course of this **14-day analytics lifecycle**, my objective was to transform raw enterprise sales data into high-impact operational intelligence. I took a 1,000-order transaction dataset, built a normalized 3-tier dimensional star schema in SQLite, performed rigorous univariate, bivariate, and multivariate statistical modeling, answered 7 critical business questions using advanced SQL queries with window functions and multi-table joins, and finally designed an executive KPI dashboard mock-up in PowerPoint and HTML.  
> 
> Let's dive right into the key insights and data architecture!"

---

### Part 2: Executive KPI Scorecard & EDA Highlights (0:45 – 2:00)
**Screen Cue:** *Transition to Slide 2 (`Executive Scorecard: North Star KPIs`) or switch to `dashboard/interactive_dashboard_mockup.html`.*

> **Spoken Script:**  
> "Looking at our Executive Scorecard on the screen, our company achieved **₹139.40 Million in Gross Revenue** across exactly 1,000 transactions in FY 2025, exceeding the annual internal baseline by 16.2%.  
> 
> Our **Average Order Value (AOV)** stands at a healthy **₹139,399**, serving 947 unique customers across 8 major Indian commercial hubs.  
> 
> During our univariate analysis in Days 4 through 6, three critical discoveries emerged:  
> First, **Electronics** is our dominant revenue driver, accounting for **₹50.78 Million**—or over 36.4% of total sales—with Laptops and Mobiles generating virtually equal revenue.  
> Second, geographically, **Patna** leads in total transaction volume with 147 orders generating ₹20.39 Million, while **Bengaluru** captures the highest Average Order Value at **₹153,882**, representing a premium basket size that is over ₹14,000 above the national average.  
> Third, our temporal velocity revealed strong demand momentum in March and June, culminating in our peak order volume in December with 98 transactions."

---

### Part 3: Deep-Dive into Complex SQL Queries (2:00 – 3:45)
**Screen Cue:** *Switch screen share to VS Code / SQL editor showing `sql/business_queries.sql` and the output CSV tables.*

> **Spoken Script:**  
> "Now, let's step into the database layer. In Day 3, I normalized the raw data into a **3NF Star Schema** featuring `dim_customers`, `dim_products`, `dim_date`, and `fact_orders`. This allowed us to execute production-grade SQL queries to answer 7 strategic business questions. I'd like to highlight two complex queries:  
> 
> *(Point cursor to Query 1 on screen)*  
> First, **Business Question 1**: *What are the top 5 products by revenue in the last 6 months?*  
> To solve this, I constructed a Common Table Expression that joins `fact_orders` with `dim_products` and `dim_date`, filters transactions starting from July 1st, 2025, aggregates units and revenue, and applies the `DENSE_RANK()` analytic window function. As you can see from our verified output, **Laptops** ranked #1 with ₹13.01 Million, followed closely by **Books** at ₹12.74 Million and **Chairs** at ₹11.56 Million.  
> 
> *(Scroll down to Query 6 on screen)*  
> Next, **Business Question 6**: *Customer Retention & Repeat Purchase Analysis.*  
> This query aggregates order frequency at the customer level to classify users into one-time vs repeat buyers. The result is eye-opening: Our **repeat purchase rate is currently 5.49%**—52 loyal repeat buyers who contributed **₹16.17 Million** (11.6% of gross revenue). This proved that while our top-of-funnel customer acquisition engine is exceptionally healthy, customer retention represents our single greatest growth opportunity.  
> 
> Every query was validated against Python Pandas calculations with zero discrepancy and executed in under 5 milliseconds."

---

### Part 4: Multivariate Modeling & RFM Customer Segmentation (3:45 – 4:45)
**Screen Cue:** *Switch back to presentation deck Slide 5 (`Customer Segmentation: RFM Clusters & Correlation Matrix`).*

> **Spoken Script:**  
> "In Days 10 and 11, we progressed to multivariate analysis and algorithmic clustering.  
> 
> Our Pearson correlation heatmap confirmed strong linear relationships between Quantity ($r = +0.647$) and Unit Price ($r = +0.704$) with Total Sales, while Customer Age showed virtually zero correlation ($r = +0.012$), proving broad multi-generational appeal.  
> 
> Using Recency, Frequency, and Monetary modeling, we segmented our customer base into 4 distinct quadrants:  
> - **Champions & VIPs:** 256 accounts contributing **₹63.26 Million** with an average spend of ₹247,000.  
> - **High-Value At-Risk:** 223 accounts who previously spent over **₹51.52 Million**, but haven't purchased in over 270 days.  
> 
> Formal hypothesis testing via **One-Way ANOVA** ($p = 0.58$) and **Chi-Square test of independence** ($p = 0.059$) confirmed that product choice and spending power are statistically consistent across gender and demographic categories."

---

### Part 5: Static Dashboard Mock-Up & Strategic Roadmap (4:45 – 5:45)
**Screen Cue:** *Show Slide 6 (`Strategic Recommendations & Business Roadmap`) or the interactive HTML dashboard.*

> **Spoken Script:**  
> "Synthesizing all EDA and SQL findings, I created this static executive dashboard mock-up proposing four high-ROI business initiatives:  
> 
> 1. **Establish a VIP Concierge Program:** Our Champions and High-Value accounts drive over 71.8% of total revenue. A dedicated loyalty tier will protect this core asset.  
> 2. **Automate Post-Purchase Retention Workflows:** By introducing automated email and SMS nurture sequences at Day 30 and 60, moving our repeat purchase rate from 5.5% toward the 15% industry standard can unlock an estimated **₹12M to ₹18M in recurring annual revenue**.  
> 3. **Regional Fulfillment Hubs:** Establishing micro-distribution points in Patna and Bengaluru will optimize logistics costs and capital efficiency.  
> 4. **Targeted Merchandising:** Capitalizing on Millennial males in Electronics and Gen X females in Education and Fashion."

---

### Part 6: Conclusion & Call to Action (5:45 – 6:15)
**Screen Cue:** *Full-screen webcam with GitHub repository README shown on screen.*

> **Spoken Script:**  
> "All deliverables—including the full Exploratory Data Analysis report, the SQLite database, production SQL scripts with exported results, high-resolution 300 DPI visualizations, and the PowerPoint dashboard mock-up—are completely documented and accessible in my GitHub repository.  
> 
> A huge thank you to the **ApexPlanet Software Pvt. Ltd.** leadership and mentoring team for this rigorous and rewarding internship challenge.  
> 
> Thank you for watching, and I look forward to your thoughts and feedback in the comments!"

---

## Ready-to-Post LinkedIn Caption & Copy

```text
🚀 Excited to share the completion of Task 2: Exploratory Data Analysis (EDA) & Business Intelligence for the ApexPlanet Software Pvt. Ltd. Data Analytics Internship!

Over an intensive 14-day analytics lifecycle, I developed an end-to-end BI solution analyzing 1,000 enterprise sales transactions (FY 2025):

📊 Key Project Milestones:
🔹 Relational Modeling: Architected a normalized 3NF Star Schema in SQLite (dim_customers, dim_products, dim_date, fact_orders).
🔹 Advanced SQL: Formulated and executed 7 complex business queries leveraging CTEs, multi-table joins, and window functions (DENSE_RANK, LAG, AVG OVER).
🔹 Statistical Rigor: Conducted univariate, bivariate, and multivariate analysis, including RFM customer segmentation, Pearson correlation matrices, and formal hypothesis testing (ANOVA, Chi-Square, Welch's t-test).
🔹 Executive Scorecard & Dashboard Mock-Up: Programmatically built a 16:9 PowerPoint dashboard deck (.pptx) and interactive HTML dashboard proposing North Star KPIs.

💡 Standout Business Insights:
• Gross Revenue reached ₹139.40M (+16.2% over target) with an AOV of ₹139,399.
• Electronics led all categories with ₹50.78M (36.4% market share).
• Bengaluru recorded the highest basket size (₹153,882 AOV), while Patna drove volume leadership (147 orders).
• Repeat customer rate currently stands at 5.49%—identifying a massive ₹15M+ annual growth opportunity through automated CRM retention sequences.

Check out the 5-minute video walkthrough above! Full code, SQL queries, interactive dashboard, and reports are available on GitHub: [Link in Comments]

#DataAnalytics #BusinessIntelligence #SQL #Python #EDA #DataScience #ApexPlanet #DashboardDesign #InternshipExperience #DataStorytelling
```
