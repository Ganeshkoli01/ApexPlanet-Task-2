"""
==============================================================================
APEXPLANET SOFTWARE PVT. LTD. - INTERNSHIP PROGRAM
TASK 2: EXPLORATORY DATA ANALYSIS (EDA) & BUSINESS INTELLIGENCE
TIMELINE: 14 DAYS
------------------------------------------------------------------------------
DAY 6: TEMPORAL VELOCITY, TREND & SEASONALITY ANALYSIS
Comments / Documentation:
- Day 6 Focus: Time-series analysis, monthly revenue trajectory,
  day-of-week velocity, weekend vs. weekday seasonality, and MoM growth metrics.
- Author: Antigravity AI Data Analytics Pair Programmer
- Date: 2026-10-29
==============================================================================
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def run_day_06_temporal():
    print("=" * 80)
    print("[DAY 6] INITIATING TEMPORAL VELOCITY, TREND & SEASONALITY ANALYSIS")
    print("=" * 80)
    
    # Day 6: Step 6.1 - Load cleaned dataset
    cleaned_path = "data/processed/sales_dataset_cleaned.csv"
    df = pd.read_csv(cleaned_path)
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    
    # Day 6: Step 6.2 - Monthly Trajectory & MoM Growth
    print("\n[Day 6] Computing Monthly Performance & Growth:")
    # Filter only 2025 full months (since 2026-01-01 has 1 order)
    df["Year_Month"] = df["Order_Date"].dt.to_period("M").astype(str)
    
    monthly = df.groupby("Year_Month").agg(
        Total_Revenue=("Total_Sales", "sum"),
        Order_Count=("Order_ID", "count"),
        Unique_Customers=("Customer_ID", "nunique"),
        Avg_Order_Value=("Total_Sales", "mean"),
        Total_Units=("Quantity", "sum")
    ).reset_index()
    
    monthly["MoM_Revenue_Growth_Pct"] = monthly["Total_Revenue"].pct_change() * 100
    monthly["MoM_Order_Growth_Pct"] = monthly["Order_Count"].pct_change() * 100
    
    print(monthly.to_string(index=False))
    os.makedirs("reports", exist_ok=True)
    monthly.to_csv("reports/day06_temporal_monthly_summary.csv", index=False)
    
    # Day 6: Step 6.3 - Day of Week & Weekend Seasonality
    print("\n[Day 6] Computing Day of Week & Weekend Seasonality:")
    dow_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    dow_summary = df.groupby("Day_Name").agg(
        Total_Revenue=("Total_Sales", "sum"),
        Order_Count=("Order_ID", "count"),
        Avg_Order_Value=("Total_Sales", "mean")
    ).reindex(dow_order).reset_index()
    
    dow_summary["Revenue_Share_Pct"] = (dow_summary["Total_Revenue"] / df["Total_Sales"].sum()) * 100
    print(dow_summary.to_string(index=False))
    dow_summary.to_csv("reports/day06_temporal_dow_summary.csv", index=False)
    
    weekend_comp = df.groupby("Is_Weekend").agg(
        Total_Revenue=("Total_Sales", "sum"),
        Order_Count=("Order_ID", "count"),
        Avg_Order_Value=("Total_Sales", "mean")
    ).reset_index()
    weekend_comp["Type"] = weekend_comp["Is_Weekend"].map({0: "Weekday (Mon-Fri)", 1: "Weekend (Sat-Sun)"})
    print("\nWeekday vs Weekend Comparison:")
    print(weekend_comp[["Type", "Order_Count", "Total_Revenue", "Avg_Order_Value"]].to_string(index=False))
    
    # Day 6: Step 6.4 - Visualizations Styling
    os.makedirs("figures", exist_ok=True)
    sns.set_theme(style="whitegrid")
    
    # Day 6: Step 6.5 - Figure 5: Monthly Revenue & Order Volume
    print("\n[Day 6] Rendering Figure 5: Monthly Trajectory...")
    # Plot 2025 months (exclude isolated Jan 2026 single-day point for visual clarity)
    monthly_2025 = monthly[monthly["Year_Month"].str.startswith("2025")].copy()
    
    fig, ax1 = plt.subplots(figsize=(14, 6))
    ax2 = ax1.twinx()
    
    sns.barplot(x="Year_Month", y=monthly_2025["Total_Revenue"]/1e6, data=monthly_2025, ax=ax1, color="#2b5c8f", alpha=0.85)
    ax2.plot(monthly_2025.index, monthly_2025["Order_Count"], color="#d90429", marker="o", linewidth=3, label="Order Count")
    
    ax1.set_title("Day 6: Monthly Revenue & Order Volume Trajectory (FY 2025)", fontsize=14, fontweight="bold", pad=15)
    ax1.set_xlabel("Year-Month", fontsize=11)
    ax1.set_ylabel("Total Revenue (₹ Millions)", fontsize=11, color="#2b5c8f")
    ax2.set_ylabel("Order Volume", fontsize=11, color="#d90429")
    ax2.grid(False)
    
    for idx, row in monthly_2025.iterrows():
        ax1.annotate(f"₹{row['Total_Revenue']/1e6:.2f}M", 
                     (idx, (row['Total_Revenue']/1e6) / 2),
                     ha="center", va="center", color="white", fontweight="bold", fontsize=9)
        ax2.annotate(f"{int(row['Order_Count'])}", 
                     (idx, row['Order_Count'] + 1.5),
                     ha="center", va="bottom", color="#d90429", fontweight="bold", fontsize=9)
    
    ax1.tick_params(axis="x", rotation=45)
    plt.tight_layout()
    fig5_path = "figures/fig05_temporal_monthly_trends.png"
    plt.savefig(fig5_path, dpi=300)
    plt.close()
    print(f"[Day 6] Figure 5 saved to: {fig5_path}")
    
    # Day 6: Step 6.6 - Figure 6: Day of Week & Seasonality Heatmap
    print("[Day 6] Rendering Figure 6: Day of Week Seasonality...")
    fig, axes = plt.subplots(1, 2, figsize=(16, 5))
    fig.suptitle("Day 6: Weekly Seasonality & Velocity Analysis", fontsize=14, fontweight="bold", y=1.02)
    
    # Subplot 1: Day of Week Revenue Bar Chart
    ax_dow = axes[0]
    sns.barplot(x="Day_Name", y=dow_summary["Total_Revenue"]/1e6, data=dow_summary, ax=ax_dow, palette="coolwarm", hue="Day_Name", legend=False)
    ax_dow.set_title("Revenue by Day of Week", fontsize=12, fontweight="bold")
    ax_dow.set_ylabel("Revenue (₹ Millions)", fontsize=10)
    ax_dow.set_xlabel("Day of Week", fontsize=10)
    ax_dow.tick_params(axis="x", rotation=30)
    
    # Subplot 2: Heatmap of Month vs Day of Week
    df_2025 = df[df["Year"] == 2025].copy()
    pivot_heatmap = df_2025.pivot_table(index="Month_Name", columns="Day_Name", values="Total_Sales", aggfunc="sum")
    # Sort index by calendar month and columns by dow
    month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    pivot_heatmap = pivot_heatmap.reindex(index=month_order, columns=dow_order) / 1e6
    
    ax_heat = axes[1]
    sns.heatmap(pivot_heatmap, cmap="YlGnBu", annot=True, fmt=".1f", ax=ax_heat, cbar_kws={"label": "Sales (₹M)"})
    ax_heat.set_title("Heatmap: Sales by Month & Day of Week (₹ Millions)", fontsize=12, fontweight="bold")
    ax_heat.set_ylabel("Month", fontsize=10)
    ax_heat.set_xlabel("Day of Week", fontsize=10)
    
    plt.tight_layout()
    fig6_path = "figures/fig06_temporal_dayofweek_seasonality.png"
    plt.savefig(fig6_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"[Day 6] Figure 6 saved to: {fig6_path}")
    
    print("\n" + "=" * 80)
    print("[DAY 6 COMPLETE] Temporal Velocity, Trend & Seasonality Analysis completed.")
    print("=" * 80)

if __name__ == "__main__":
    run_day_06_temporal()
