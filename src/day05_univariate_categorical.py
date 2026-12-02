"""
==============================================================================
APEXPLANET SOFTWARE PVT. LTD. - INTERNSHIP PROGRAM
TASK 2: EXPLORATORY DATA ANALYSIS (EDA) & BUSINESS INTELLIGENCE
TIMELINE: 14 DAYS
------------------------------------------------------------------------------
DAY 5: CATEGORICAL UNIVARIATE ANALYSIS & PARETO DISTRIBUTIONS
Comments / Documentation:
- Day 5 Focus: Categorical frequency tables, relative percentages,
  demographic breakdowns, and Pareto (80/20) analysis.
- Author: Antigravity AI Data Analytics Pair Programmer
- Date: 2026-10-29
==============================================================================
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def run_day_05_categorical():
    print("=" * 80)
    print("[DAY 5] INITIATING CATEGORICAL UNIVARIATE ANALYSIS & PARETO DISTRIBUTIONS")
    print("=" * 80)
    
    # Day 5: Step 5.1 - Load cleaned dataset
    cleaned_path = "data/processed/sales_dataset_cleaned.csv"
    df = pd.read_csv(cleaned_path)
    
    cat_cols = ["Category", "Product", "City", "Gender", "Age_Group"]
    
    # Day 5: Step 5.2 - Generate Categorical Frequency Tables
    print("\n[Day 5] Computing Frequency & Percentage Distributions:")
    os.makedirs("reports", exist_ok=True)
    
    for col in cat_cols:
        freq_df = df[col].value_counts().reset_index()
        freq_df.columns = [col, "Count"]
        freq_df["Percentage"] = (freq_df["Count"] / len(df) * 100).round(2)
        
        # Calculate revenue generated per category/entity
        rev_df = df.groupby(col)["Total_Sales"].sum().reset_index()
        rev_df.rename(columns={"Total_Sales": "Total_Revenue"}, inplace=True)
        merged = pd.merge(freq_df, rev_df, on=col)
        merged["Revenue_Share_Pct"] = (merged["Total_Revenue"] / df["Total_Sales"].sum() * 100).round(2)
        merged = merged.sort_values(by="Total_Revenue", ascending=False)
        
        print(f"\n--- {col} Distribution ---")
        print(merged.to_string(index=False))
        merged.to_csv(f"reports/day05_{col.lower()}_distribution.csv", index=False)
        
    # Day 5: Step 5.3 - Visualizations Styling
    os.makedirs("figures", exist_ok=True)
    sns.set_theme(style="whitegrid")
    
    # Day 5: Step 5.4 - Generate Figure 3: Categorical Distributions
    print("\n[Day 5] Rendering Figure 3: Categorical Breakdown Grid...")
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle("Day 5: Categorical Distributions & Demographic Breakdown", fontsize=16, fontweight="bold", y=0.98)
    
    # Subplot 1: Product Categories by Revenue and Count
    cat_summary = df.groupby("Category").agg(Revenue=("Total_Sales", "sum"), Orders=("Order_ID", "count")).sort_values("Revenue", ascending=False)
    ax1 = axes[0, 0]
    sns.barplot(x=cat_summary.index, y=cat_summary["Revenue"] / 1e6, ax=ax1, palette="mako")
    ax1.set_title("Total Revenue by Category (in ₹ Millions)", fontsize=12, fontweight="bold")
    ax1.set_ylabel("Revenue (₹ Millions)", fontsize=10)
    ax1.set_xlabel("Category", fontsize=10)
    for p in ax1.patches:
        ax1.annotate(f"₹{p.get_height():.1f}M", (p.get_x() + p.get_width() / 2., p.get_height() / 2),
                     ha="center", va="center", color="white", fontweight="bold", fontsize=10)
        
    # Subplot 2: City Leaderboard by Orders
    ax2 = axes[0, 1]
    city_counts = df["City"].value_counts()
    sns.barplot(x=city_counts.values, y=city_counts.index, ax=ax2, palette="crest")
    ax2.set_title("Order Volume by Geographic City", fontsize=12, fontweight="bold")
    ax2.set_xlabel("Number of Orders", fontsize=10)
    ax2.set_ylabel("City", fontsize=10)
    for p in ax2.patches:
        ax2.annotate(f"{int(p.get_width())}", (p.get_width() - 8, p.get_y() + p.get_height() / 2.),
                     ha="center", va="center", color="white", fontweight="bold", fontsize=10)
        
    # Subplot 3: Age Group Distribution Donut
    ax3 = axes[1, 0]
    age_counts = df["Age_Group"].value_counts()
    colors_donut = ["#3a86ff", "#8338ec", "#ff006e", "#fb5607"]
    wedges, texts, autotexts = ax3.pie(
        age_counts.values, labels=age_counts.index, autopct="%1.1f%%",
        startangle=140, colors=colors_donut, wedgeprops=dict(width=0.4, edgecolor="white", linewidth=2)
    )
    plt.setp(autotexts, size=10, weight="bold", color="white")
    ax3.set_title("Customer Demographic by Age Group", fontsize=12, fontweight="bold")
    
    # Subplot 4: Gender Split Donut
    ax4 = axes[1, 1]
    gender_counts = df["Gender"].value_counts()
    wedges, texts, autotexts = ax4.pie(
        gender_counts.values, labels=gender_counts.index, autopct="%1.1f%%",
        startangle=90, colors=["#4361ee", "#f72585"], wedgeprops=dict(width=0.4, edgecolor="white", linewidth=2)
    )
    plt.setp(autotexts, size=11, weight="bold", color="white")
    ax4.set_title("Customer Demographic by Gender", fontsize=12, fontweight="bold")
    
    plt.tight_layout()
    fig3_path = "figures/fig03_categorical_distributions.png"
    plt.savefig(fig3_path, dpi=300)
    plt.close()
    print(f"[Day 5] Figure 3 saved to: {fig3_path}")
    
    # Day 5: Step 5.5 - Generate Figure 4: Pareto Analysis (80/20 Rule)
    print("[Day 5] Rendering Figure 4: Pareto Analysis of Products & Cities...")
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    fig.suptitle("Day 5: Pareto Analysis (Cumulative Revenue Contribution)", fontsize=16, fontweight="bold", y=1.02)
    
    # Product Pareto
    prod_pareto = df.groupby("Product")["Total_Sales"].sum().sort_values(ascending=False).reset_index()
    prod_pareto["Cum_Pct"] = (prod_pareto["Total_Sales"].cumsum() / prod_pareto["Total_Sales"].sum()) * 100
    
    ax_p = axes[0]
    ax_p2 = ax_p.twinx()
    sns.barplot(x="Product", y=prod_pareto["Total_Sales"]/1e6, data=prod_pareto, ax=ax_p, color="#2b5c8f")
    ax_p2.plot(prod_pareto.index, prod_pareto["Cum_Pct"], color="#d90429", marker="o", linewidth=2.5)
    ax_p2.axhline(80, color="#6c757d", linestyle="--", linewidth=1.5, label="80% Threshold")
    ax_p.set_title("Product Pareto Revenue Distribution", fontsize=12, fontweight="bold")
    ax_p.set_ylabel("Revenue (₹ Millions)", fontsize=10)
    ax_p2.set_ylabel("Cumulative Percentage (%)", fontsize=10)
    ax_p2.set_ylim(0, 110)
    ax_p2.legend(loc="lower right")
    
    # City Pareto
    city_pareto = df.groupby("City")["Total_Sales"].sum().sort_values(ascending=False).reset_index()
    city_pareto["Cum_Pct"] = (city_pareto["Total_Sales"].cumsum() / city_pareto["Total_Sales"].sum()) * 100
    
    ax_c = axes[1]
    ax_c2 = ax_c.twinx()
    sns.barplot(x="City", y=city_pareto["Total_Sales"]/1e6, data=city_pareto, ax=ax_c, color="#1b9e77")
    ax_c2.plot(city_pareto.index, city_pareto["Cum_Pct"], color="#d90429", marker="o", linewidth=2.5)
    ax_c2.axhline(80, color="#6c757d", linestyle="--", linewidth=1.5, label="80% Threshold")
    ax_c.set_title("City Pareto Revenue Distribution", fontsize=12, fontweight="bold")
    ax_c.set_ylabel("Revenue (₹ Millions)", fontsize=10)
    ax_c2.set_ylabel("Cumulative Percentage (%)", fontsize=10)
    ax_c2.set_ylim(0, 110)
    ax_c.tick_params(axis="x", rotation=30)
    ax_c2.legend(loc="lower right")
    
    plt.tight_layout()
    fig4_path = "figures/fig04_pareto_analysis_products_cities.png"
    plt.savefig(fig4_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"[Day 5] Figure 4 saved to: {fig4_path}")
    
    print("\n" + "=" * 80)
    print("[DAY 5 COMPLETE] Categorical Univariate Analysis & Pareto Distributions completed.")
    print("=" * 80)

if __name__ == "__main__":
    run_day_05_categorical()
