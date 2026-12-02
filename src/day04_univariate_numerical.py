"""
==============================================================================
APEXPLANET SOFTWARE PVT. LTD. - INTERNSHIP PROGRAM
TASK 2: EXPLORATORY DATA ANALYSIS (EDA) & BUSINESS INTELLIGENCE
TIMELINE: 14 DAYS
------------------------------------------------------------------------------
DAY 4: DESCRIPTIVE STATISTICS & UNIVARIATE NUMERICAL ANALYSIS
Comments / Documentation:
- Day 4 Focus: Parametric & non-parametric descriptive statistics,
  skewness, kurtosis, outlier detection (IQR & Z-score), publication-quality
  distribution charts and boxplots.
- Author: Antigravity AI Data Analytics Pair Programmer
- Date: 2026-10-29
==============================================================================
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

def run_day_04_numerical():
    print("=" * 80)
    print("[DAY 4] INITIATING DESCRIPTIVE STATISTICS & UNIVARIATE NUMERICAL ANALYSIS")
    print("=" * 80)
    
    # Day 4: Step 4.1 - Load cleaned dataset
    cleaned_path = "data/processed/sales_dataset_cleaned.csv"
    df = pd.read_csv(cleaned_path)
    
    num_cols = ["Quantity", "Unit_Price", "Total_Sales", "Age"]
    
    # Day 4: Step 4.2 - Compute Comprehensive Statistical Summary
    print("\n[Day 4] Computing Statistical Metrics (Parametric & Non-Parametric):")
    summary_metrics = []
    
    for col in num_cols:
        series = df[col]
        mean_val = series.mean()
        std_val = series.std()
        median_val = series.median()
        q25 = series.quantile(0.25)
        q75 = series.quantile(0.75)
        iqr = q75 - q25
        skew_val = series.skew()
        kurt_val = series.kurtosis()
        
        # Outlier bounds (Tukey's fences)
        lower_fence = q25 - 1.5 * iqr
        upper_fence = q75 + 1.5 * iqr
        outliers_iqr = series[(series < lower_fence) | (series > upper_fence)]
        
        # Z-score outliers (> 3 std dev)
        z_scores = np.abs(stats.zscore(series))
        outliers_z = series[z_scores > 3]
        
        summary_metrics.append({
            "Metric": col,
            "Count": len(series),
            "Mean": round(mean_val, 2),
            "Std_Dev": round(std_val, 2),
            "Median": round(median_val, 2),
            "IQR": round(iqr, 2),
            "Min": round(series.min(), 2),
            "Max": round(series.max(), 2),
            "Skewness": round(skew_val, 3),
            "Kurtosis": round(kurt_val, 3),
            "IQR_Outliers_Count": len(outliers_iqr),
            "Z_Outliers_Count": len(outliers_z)
        })
        
    stats_df = pd.DataFrame(summary_metrics)
    print(stats_df.to_string(index=False))
    
    # Save statistical summary table
    os.makedirs("reports", exist_ok=True)
    stats_df.to_csv("reports/day04_numerical_summary_stats.csv", index=False)
    
    # Day 4: Step 4.3 - Visualizations Styling & Configuration
    os.makedirs("figures", exist_ok=True)
    sns.set_theme(style="whitegrid", palette="deep")
    plt.rcParams.update({
        "font.sans-serif": "Arial",
        "font.family": "sans-serif",
        "axes.edgecolor": "#cccccc",
        "axes.linewidth": 1.0,
        "grid.color": "#e0e0e0",
        "grid.linestyle": "--"
    })
    
    # Day 4: Step 4.4 - Generate Figure 1: Numerical Distributions (Histograms + KDE)
    print("\n[Day 4] Rendering Figure 1: Histograms and KDE distributions...")
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Day 4: Univariate Numerical Distributions (ApexPlanet Sales)", fontsize=16, fontweight="bold", y=0.98)
    
    colors = ["#2b5c8f", "#d95f02", "#1b9e77", "#7570b3"]
    
    for idx, (col, ax, color) in enumerate(zip(num_cols, axes.flatten(), colors)):
        sns.histplot(df[col], kde=True, ax=ax, color=color, bins=25, edgecolor="black", alpha=0.6)
        mean_val = df[col].mean()
        median_val = df[col].median()
        ax.axvline(mean_val, color="#d90429", linestyle="--", linewidth=2, label=f"Mean: {mean_val:,.1f}")
        ax.axvline(median_val, color="#06d6a0", linestyle="-", linewidth=2, label=f"Median: {median_val:,.1f}")
        ax.set_title(f"Distribution of {col}", fontsize=12, fontweight="bold")
        ax.set_xlabel(col, fontsize=10)
        ax.set_ylabel("Frequency", fontsize=10)
        ax.legend(frameon=True, facecolor="white")
    
    plt.tight_layout()
    fig1_path = "figures/fig01_numerical_distributions.png"
    plt.savefig(fig1_path, dpi=300)
    plt.close()
    print(f"[Day 4] Figure 1 saved to: {fig1_path}")
    
    # Day 4: Step 4.5 - Generate Figure 2: Boxplots & Outlier Inspection
    print("[Day 4] Rendering Figure 2: Boxplots & Dispersion Analysis...")
    fig, axes = plt.subplots(1, 4, figsize=(16, 5))
    fig.suptitle("Day 4: Boxplots & Outlier Diagnostics (Tukey's Fences)", fontsize=16, fontweight="bold", y=1.02)
    
    for idx, (col, ax, color) in enumerate(zip(num_cols, axes, colors)):
        sns.boxplot(y=df[col], ax=ax, color=color, width=0.4, fliersize=5)
        ax.set_title(f"{col}", fontsize=12, fontweight="bold")
        ax.set_ylabel(col, fontsize=10)
    
    plt.tight_layout()
    fig2_path = "figures/fig02_numerical_boxplots_outliers.png"
    plt.savefig(fig2_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"[Day 4] Figure 2 saved to: {fig2_path}")
    
    print("\n" + "=" * 80)
    print("[DAY 4 COMPLETE] Descriptive Statistics & Univariate Numerical Analysis completed.")
    print("=" * 80)

if __name__ == "__main__":
    run_day_04_numerical()
