"""
==============================================================================
APEXPLANET SOFTWARE PVT. LTD. - INTERNSHIP PROGRAM
TASK 2: EXPLORATORY DATA ANALYSIS (EDA) & BUSINESS INTELLIGENCE
TIMELINE: 14 DAYS
------------------------------------------------------------------------------
DAY 1: PROJECT KICKOFF, ENVIRONMENT SETUP & DATA QUALITY AUDIT
Comments / Documentation:
- Day 1 Focus: Data Ingestion, Schema Inspection, Missing Value & Duplicate Key Audit.
- Author: Antigravity AI Data Analytics Pair Programmer
- Date: 2026-10-29
==============================================================================
"""

import os
import sys
import pandas as pd
import numpy as np

def run_day_01_audit():
    # Day 1: Step 1.1 - Define file paths and verify source data existence
    print("=" * 80)
    print("[DAY 1] INITIATING PROJECT KICKOFF & DATA QUALITY AUDIT")
    print("=" * 80)
    
    excel_path = "ApexPlanet_DataAnalytics_Dataset (4).xlsx"
    if not os.path.exists(excel_path):
        raise FileNotFoundError(f"[Day 1 Error] Source file {excel_path} not found.")
    
    # Day 1: Step 1.2 - Ingest dataset from Excel
    print(f"[Day 1] Loading raw dataset from: {excel_path}...")
    df_raw = pd.read_excel(excel_path)
    print(f"[Day 1] Dataset successfully ingested. Dimensions: {df_raw.shape[0]} rows, {df_raw.shape[1]} columns.")
    
    # Day 1: Step 1.3 - Export raw snapshot to CSV for fast access and reproducibility
    os.makedirs("data/raw", exist_ok=True)
    raw_csv_path = "data/raw/sales_dataset_raw.csv"
    df_raw.to_csv(raw_csv_path, index=False)
    print(f"[Day 1] Raw dataset archived to: {raw_csv_path}")
    
    # Day 1: Step 1.4 - Schema & Data Type Inspection
    print("\n[Day 1] Schema & Data Type Inspection:")
    schema_info = []
    for col in df_raw.columns:
        schema_info.append({
            "Column": col,
            "Non-Null Count": df_raw[col].notnull().sum(),
            "Null Count": df_raw[col].isnull().sum(),
            "Null Pct (%)": round((df_raw[col].isnull().sum() / len(df_raw)) * 100, 2),
            "Data Type": str(df_raw[col].dtype),
            "Unique Values": df_raw[col].nunique(),
            "Sample Value": str(df_raw[col].dropna().iloc[0]) if len(df_raw[col].dropna()) > 0 else "N/A"
        })
    schema_df = pd.DataFrame(schema_info)
    print(schema_df.to_string(index=False))
    
    # Day 1: Step 1.5 - Primary Key & Uniqueness Audit
    print("\n[Day 1] Primary Key Uniqueness Check:")
    total_rows = len(df_raw)
    unique_orders = df_raw["Order_ID"].nunique()
    print(f"Total Rows: {total_rows}")
    print(f"Unique Order_IDs: {unique_orders}")
    
    duplicated_orders = df_raw[df_raw.duplicated(subset=["Order_ID"], keep=False)]
    if len(duplicated_orders) > 0:
        print(f"[Day 1 Warning] Found {len(duplicated_orders)} rows sharing duplicated Order_IDs!")
        dup_breakdown = duplicated_orders.groupby("Order_ID").agg(
            Count=("Order_ID", "count"),
            Unique_Customers=("Customer_ID", "nunique"),
            Unique_Dates=("Order_Date", "nunique"),
            Total_Sales_Sum=("Total_Sales", "sum")
        )
        print(dup_breakdown)
    else:
        print("[Day 1] No duplicate Order_IDs detected.")
        
    # Day 1: Step 1.6 - Missing Value Assessment
    print("\n[Day 1] Missing Value Assessment:")
    missing = df_raw.isnull().sum()
    missing_cols = missing[missing > 0]
    if len(missing_cols) > 0:
        for col, count in missing_cols.items():
            pct = (count / total_rows) * 100
            print(f"- Column '{col}': {count} missing values ({pct:.2f}%)")
    else:
        print("[Day 1] Zero missing values detected across all columns.")
        
    # Day 1: Step 1.7 - Mathematical Integrity Check (Quantity * Unit_Price == Total_Sales)
    print("\n[Day 1] Mathematical Reconciliation Check:")
    calculated_sales = df_raw["Quantity"] * df_raw["Unit_Price"]
    discrepancy = (calculated_sales - df_raw["Total_Sales"]).abs()
    max_discrepancy = discrepancy.max()
    print(f"Max Discrepancy between (Quantity * Unit_Price) and Total_Sales: {max_discrepancy:.6f}")
    if max_discrepancy < 1e-4:
        print("[Day 1] Mathematical integrity verified: Total_Sales matches Quantity * Unit_Price exactly.")
    else:
        print(f"[Day 1 Warning] Discrepancies detected! Count: {(discrepancy > 1e-4).sum()}")
        
    # Day 1: Step 1.8 - Log Day 1 Completion Status
    print("\n" + "=" * 80)
    print("[DAY 1 COMPLETE] Data Ingestion and Quality Audit successfully executed.")
    print("=" * 80)
    return schema_df

if __name__ == "__main__":
    run_day_01_audit()
