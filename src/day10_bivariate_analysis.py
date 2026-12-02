"""
==============================================================================
APEXPLANET SOFTWARE PVT. LTD. - INTERNSHIP PROGRAM
TASK 2: EXPLORATORY DATA ANALYSIS (EDA) & BUSINESS INTELLIGENCE
TIMELINE: 14 DAYS
------------------------------------------------------------------------------
DAY 10: BIVARIATE ANALYSIS & CROSS-VARIABLE DYNAMICS
Comments / Documentation:
- Day 10 Focus: Exploring bivariate relationships, price-quantity elasticity,
  age vs. category affinities, and city-level product category revenue compositions.
- Author: Antigravity AI Data Analytics Pair Programmer
- Date: 2026-10-29
==============================================================================
"""

import os
import sys
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Ensure UTF-8 output on Windows consoles
if sys.stdout.encoding != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

def run_day_10_bivariate():
    print("=" * 80)
    print("[DAY 10] INITIATING BIVARIATE ANALYSIS & CROSS-VARIABLE DYNAMICS")
    print("=" * 80)
    
    cleaned_path = "data/processed/sales_dataset_cleaned.csv"
    df = pd.read_csv(cleaned_path)
    
    os.makedirs("figures", exist_ok=True)
    os.makedirs("reports", exist_ok=True)
    sns.set_theme(style="whitegrid")
    
    # Day 10: Step 10.1 - Figure 7: Age vs Product Category Dynamics
    print("\n[Day 10] Rendering Figure 7: Age vs Product Category Dynamics...")
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    fig.suptitle("Day 10: Demographic Affinities - Customer Age by Product Category", fontsize=15, fontweight="bold", y=1.02)
    
    # Subplot A: Boxplot with swarm/stripplot
    ax1 = axes[0]
    sns.boxplot(x="Category", y="Age", data=df, ax=ax1, palette="Set2", hue="Category", legend=False, width=0.5)
    ax1.set_title("Age Distribution by Product Category", fontsize=12, fontweight="bold")
    ax1.set_ylabel("Customer Age", fontsize=10)
    ax1.set_xlabel("Product Category", fontsize=10)
    
    # Subplot B: Mean Age & Median Spend per Category
    ax2 = axes[1]
    cat_demog = df.groupby("Category").agg(
        Mean_Age=("Age", "mean"),
        Median_Spend=("Total_Sales", "median"),
        Order_Count=("Order_ID", "count")
    ).reset_index()
    
    sns.barplot(x="Category", y="Mean_Age", data=cat_demog, ax=ax2, palette="Blues_d", hue="Category", legend=False)
    ax2.set_title("Average Customer Age per Category", fontsize=12, fontweight="bold")
    ax2.set_ylabel("Mean Age (Years)", fontsize=10)
    ax2.set_ylim(30, 50)
    for p in ax2.patches:
        ax2.annotate(f"{p.get_height():.1f} yrs", (p.get_x() + p.get_width() / 2., p.get_height() - 2),
                     ha="center", va="center", color="white", fontweight="bold", fontsize=10)
        
    plt.tight_layout()
    fig7_path = "figures/fig07_bivariate_age_vs_category.png"
    plt.savefig(fig7_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"[Day 10] Figure 7 saved to: {fig7_path}")
    
    # Day 10: Step 10.2 - Figure 8: Unit Price vs Quantity (Elasticity Scatter)
    print("[Day 10] Rendering Figure 8: Price vs Quantity Elasticity Scatter Plot...")
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.scatterplot(
        x="Unit_Price", y="Quantity", hue="Category", size="Total_Sales",
        sizes=(30, 250), alpha=0.75, palette="tab10", data=df, ax=ax
    )
    # Fit linear regression trend line
    sns.regplot(x="Unit_Price", y="Quantity", data=df, scatter=False, ax=ax, color="black", line_kws={"linestyle": "--", "linewidth": 2, "label": "Trendline"})
    
    ax.set_title("Day 10: Unit Price vs. Order Quantity (Elasticity Analysis)", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Unit Price (₹)", fontsize=11)
    ax.set_ylabel("Order Quantity (Units)", fontsize=11)
    ax.legend(bbox_to_anchor=(1.02, 1), loc="upper left", frameon=True)
    
    plt.tight_layout()
    fig8_path = "figures/fig08_bivariate_price_quantity_scatter.png"
    plt.savefig(fig8_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"[Day 10] Figure 8 saved to: {fig8_path}")
    
    # Day 10: Step 10.3 - Figure 9: City vs Revenue by Category (Stacked Bar / Composition)
    print("[Day 10] Rendering Figure 9: Geographic Category Composition...")
    city_cat_pivot = df.pivot_table(index="City", columns="Category", values="Total_Sales", aggfunc="sum", fill_value=0) / 1e6
    
    fig, ax = plt.subplots(figsize=(14, 7))
    city_cat_pivot.plot(kind="bar", stacked=True, ax=ax, colormap="viridis", edgecolor="black", alpha=0.9)
    ax.set_title("Day 10: City-Level Revenue Composition by Product Category (₹ Millions)", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("City", fontsize=11)
    ax.set_ylabel("Total Revenue (₹ Millions)", fontsize=11)
    ax.tick_params(axis="x", rotation=30)
    ax.legend(title="Category", bbox_to_anchor=(1.02, 1), loc="upper left")
    
    plt.tight_layout()
    fig9_path = "figures/fig09_bivariate_city_revenue_by_category.png"
    plt.savefig(fig9_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"[Day 10] Figure 9 saved to: {fig9_path}")
    
    print("\n" + "=" * 80)
    print("[DAY 10 COMPLETE] Bivariate Analysis & Cross-Variable Dynamics completed.")
    print("=" * 80)

if __name__ == "__main__":
    run_day_10_bivariate()
