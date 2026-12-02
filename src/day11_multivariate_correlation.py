"""
==============================================================================
APEXPLANET SOFTWARE PVT. LTD. - INTERNSHIP PROGRAM
TASK 2: EXPLORATORY DATA ANALYSIS (EDA) & BUSINESS INTELLIGENCE
TIMELINE: 14 DAYS
------------------------------------------------------------------------------
DAY 11: MULTIVARIATE ANALYSIS, CORRELATIONS & RFM CUSTOMER CLUSTERING
Comments / Documentation:
- Day 11 Focus: Multivariate correlation matrices, pair plots, RFM segmentation,
  and formal statistical hypothesis testing (ANOVA, Chi-Square, t-test).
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
from scipy import stats

# Ensure UTF-8 output on Windows consoles
if sys.stdout.encoding != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

def run_day_11_multivariate():
    print("=" * 80)
    print("[DAY 11] INITIATING MULTIVARIATE ANALYSIS & RFM CLUSTERING")
    print("=" * 80)
    
    cleaned_path = "data/processed/sales_dataset_cleaned.csv"
    df = pd.read_csv(cleaned_path)
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    
    os.makedirs("figures", exist_ok=True)
    os.makedirs("reports", exist_ok=True)
    sns.set_theme(style="whitegrid")
    
    # Day 11: Step 11.1 - Correlation Matrix & Heatmap (Figure 10)
    print("\n[Day 11] Computing Pearson & Spearman Correlation Matrices...")
    num_cols = ["Quantity", "Unit_Price", "Total_Sales", "Age", "Is_Weekend", "Month"]
    corr_pearson = df[num_cols].corr(method="pearson")
    corr_spearman = df[num_cols].corr(method="spearman")
    
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    fig.suptitle("Day 11: Multivariate Correlation Heatmaps", fontsize=15, fontweight="bold", y=1.02)
    
    # Pearson
    sns.heatmap(corr_pearson, annot=True, fmt=".3f", cmap="coolwarm", vmin=-1, vmax=1, ax=axes[0], cbar_kws={"label": "Pearson r"})
    axes[0].set_title("Pearson Linear Correlation Matrix", fontsize=12, fontweight="bold")
    
    # Spearman
    sns.heatmap(corr_spearman, annot=True, fmt=".3f", cmap="vlag", vmin=-1, vmax=1, ax=axes[1], cbar_kws={"label": "Spearman rho"})
    axes[1].set_title("Spearman Rank Correlation Matrix", fontsize=12, fontweight="bold")
    
    plt.tight_layout()
    fig10_path = "figures/fig10_multivariate_correlation_heatmap.png"
    plt.savefig(fig10_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"[Day 11] Figure 10 saved to: {fig10_path}")
    
    # Day 11: Step 11.2 - Pair Plot Analysis (Figure 11)
    print("[Day 11] Rendering Figure 11: Multivariate Pair Plot...")
    sample_df = df[["Quantity", "Unit_Price", "Total_Sales", "Age", "Category"]]
    pair_grid = sns.pairplot(sample_df, hue="Category", palette="tab10", diag_kind="kde", plot_kws={"alpha": 0.6, "s": 25})
    pair_grid.fig.suptitle("Day 11: Multivariate Feature Relationships by Category", y=1.02, fontsize=14, fontweight="bold")
    
    fig11_path = "figures/fig11_multivariate_pairplot.png"
    pair_grid.savefig(fig11_path, dpi=200, bbox_inches="tight")
    plt.close()
    print(f"[Day 11] Figure 11 saved to: {fig11_path}")
    
    # Day 11: Step 11.3 - RFM Customer Segmentation & Clustering (Figure 12)
    print("[Day 11] Computing RFM (Recency, Frequency, Monetary) Customer Clusters...")
    snapshot_date = df["Order_Date"].max() + pd.Timedelta(days=1)
    
    rfm = df.groupby("Customer_ID").agg(
        Recency=("Order_Date", lambda x: (snapshot_date - x.max()).days),
        Frequency=("Order_ID", "count"),
        Monetary=("Total_Sales", "sum")
    ).reset_index()
    
    # Assign RFM Scores (1 to 4)
    rfm["R_Score"] = pd.qcut(rfm["Recency"], 4, labels=[4, 3, 2, 1]) # Lower days = better recency
    rfm["F_Score"] = rfm["Frequency"].apply(lambda x: 4 if x >= 3 else (3 if x == 2 else 1))
    rfm["M_Score"] = pd.qcut(rfm["Monetary"], 4, labels=[1, 2, 3, 4])
    
    # Segmentation Mapping
    def segment_rfm(row):
        r, f, m = int(row["R_Score"]), int(row["F_Score"]), int(row["M_Score"])
        if f >= 3 or (r >= 3 and m >= 3):
            return "Champions & VIPs"
        elif r >= 3 and f >= 2:
            return "Loyal Customers"
        elif r >= 3 and m <= 2:
            return "Recent Active Buyers"
        elif r <= 2 and m >= 3:
            return "High-Value At-Risk"
        else:
            return "Standard / Low Engagement"
            
    rfm["Segment"] = rfm.apply(segment_rfm, axis=1)
    print("\nRFM Segmentation Breakdown:")
    rfm_summary = rfm.groupby("Segment").agg(
        Customer_Count=("Customer_ID", "count"),
        Avg_Recency_Days=("Recency", "mean"),
        Avg_Orders=("Frequency", "mean"),
        Total_Revenue=("Monetary", "sum"),
        Avg_Spend=("Monetary", "mean")
    ).reset_index()
    print(rfm_summary.to_string(index=False))
    rfm_summary.to_csv("reports/day11_rfm_segments_summary.csv", index=False)
    
    # Plot Figure 12: RFM Scatter & Bar Plot
    rfm["Monetary_k"] = rfm["Monetary"] / 1e3
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    fig.suptitle("Day 11: RFM Customer Segmentation & Clustering Analysis", fontsize=15, fontweight="bold", y=1.02)
    
    # Subplot A: Recency vs Monetary scatter
    ax_rfm1 = axes[0]
    sns.scatterplot(
        x="Recency", y="Monetary_k", hue="Segment", size="Frequency",
        sizes=(40, 200), alpha=0.8, data=rfm, ax=ax_rfm1, palette="deep"
    )
    ax_rfm1.set_title("Customer Positioning: Recency vs Monetary Value", fontsize=12, fontweight="bold")
    ax_rfm1.set_xlabel("Recency (Days since last purchase)", fontsize=10)
    ax_rfm1.set_ylabel("Monetary Spend (₹ Thousands)", fontsize=10)
    ax_rfm1.legend(loc="upper right", frameon=True, fontsize=8)
    
    # Subplot B: Revenue contribution by RFM segment
    ax_rfm2 = axes[1]
    rfm_summary["Revenue_Millions"] = rfm_summary["Total_Revenue"] / 1e6
    sns.barplot(x="Segment", y="Revenue_Millions", data=rfm_summary, ax=ax_rfm2, palette="deep", hue="Segment", legend=False)
    ax_rfm2.set_title("Total Revenue by Customer Segment (₹ Millions)", fontsize=12, fontweight="bold")
    ax_rfm2.set_ylabel("Revenue (₹ Millions)", fontsize=10)
    ax_rfm2.set_xlabel("Segment", fontsize=10)
    ax_rfm2.tick_params(axis="x", rotation=25)
    for p in ax_rfm2.patches:
        ax_rfm2.annotate(f"₹{p.get_height():.1f}M", (p.get_x() + p.get_width() / 2., p.get_height() / 2),
                         ha="center", va="center", color="white", fontweight="bold", fontsize=10)
        
    plt.tight_layout()
    fig12_path = "figures/fig12_customer_rfm_segments.png"
    plt.savefig(fig12_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"[Day 11] Figure 12 saved to: {fig12_path}")
    
    # Day 11: Step 11.4 - Formal Statistical Hypothesis Testing
    print("\n[Day 11] Performing Formal Statistical Hypothesis Tests:")
    stat_tests = []
    
    # Test 1: One-way ANOVA for Total_Sales across Categories
    cat_groups = [group["Total_Sales"].values for _, group in df.groupby("Category")]
    f_stat, p_val_anova = stats.f_oneway(*cat_groups)
    stat_tests.append({
        "Test_Name": "One-Way ANOVA",
        "Variables": "Category vs Total_Sales",
        "Test_Statistic": round(f_stat, 4),
        "P_Value": f"{p_val_anova:.4e}",
        "Significant_at_0.05": p_val_anova < 0.05,
        "Conclusion": "No significant difference in order values across categories" if p_val_anova >= 0.05 else "Significant variance across categories detected"
    })
    
    # Test 2: Chi-Square Test of Independence for Gender vs Product Category
    contingency_table = pd.crosstab(df["Gender"], df["Category"])
    chi2_stat, p_val_chi2, dof, _ = stats.chi2_contingency(contingency_table)
    stat_tests.append({
        "Test_Name": "Chi-Square Independence Test",
        "Variables": "Gender vs Category",
        "Test_Statistic": round(chi2_stat, 4),
        "P_Value": f"{p_val_chi2:.4e}",
        "Significant_at_0.05": p_val_chi2 < 0.05,
        "Conclusion": "Product choice is statistically independent of gender" if p_val_chi2 >= 0.05 else "Significant dependency between gender and category"
    })
    
    # Test 3: Two-sample t-test for Total_Sales between Males and Females
    males_sales = df[df["Gender"] == "Male"]["Total_Sales"]
    females_sales = df[df["Gender"] == "Female"]["Total_Sales"]
    t_stat, p_val_ttest = stats.ttest_ind(males_sales, females_sales, equal_var=False)
    stat_tests.append({
        "Test_Name": "Welch's Two-Sample t-Test",
        "Variables": "Gender (M vs F) vs Total_Sales",
        "Test_Statistic": round(t_stat, 4),
        "P_Value": f"{p_val_ttest:.4e}",
        "Significant_at_0.05": p_val_ttest < 0.05,
        "Conclusion": "No statistically significant difference in spending between genders" if p_val_ttest >= 0.05 else "Statistically significant spending disparity between genders"
    })
    
    stat_df = pd.DataFrame(stat_tests)
    print(stat_df.to_string(index=False))
    stat_df.to_csv("reports/day11_statistical_tests_summary.csv", index=False)
    
    print("\n" + "=" * 80)
    print("[DAY 11 COMPLETE] Multivariate Analysis, Correlations & RFM Clustering completed.")
    print("=" * 80)

if __name__ == "__main__":
    run_day_11_multivariate()
