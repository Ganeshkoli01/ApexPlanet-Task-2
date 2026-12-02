"""
==============================================================================
APEXPLANET SOFTWARE PVT. LTD. - INTERNSHIP PROGRAM
TASK 2: EXPLORATORY DATA ANALYSIS (EDA) & BUSINESS INTELLIGENCE
TIMELINE: 14 DAYS
------------------------------------------------------------------------------
DAY 2: DATA CLEANING, IMPUTATION & FEATURE ENGINEERING
Comments / Documentation:
- Day 2 Focus: Handling missing values, date casting, surrogate keys, and feature engineering.
- Author: Antigravity AI Data Analytics Pair Programmer
- Date: 2026-10-29
==============================================================================
"""

import os
import pandas as pd
import numpy as np

def run_day_02_cleaning():
    print("=" * 80)
    print("[DAY 2] INITIATING DATA CLEANING & FEATURE ENGINEERING")
    print("=" * 80)
    
    # Day 2: Step 2.1 - Load raw dataset
    raw_path = "data/raw/sales_dataset_raw.csv"
    if not os.path.exists(raw_path):
        raw_path = "ApexPlanet_DataAnalytics_Dataset (4).xlsx"
        df = pd.read_excel(raw_path)
    else:
        df = pd.read_csv(raw_path)
    
    print(f"[Day 2] Starting with {len(df)} records.")
    
    # Day 2: Step 2.2 - Date Type Casting & Validation
    print("[Day 2] Converting Order_Date to standard ISO datetime...")
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    print(f"[Day 2] Date span: {df['Order_Date'].min().date()} to {df['Order_Date'].max().date()}")
    
    # Day 2: Step 2.3 - Missing Value Imputation (City & Age)
    print("\n[Day 2] Addressing Missing Values in 'City' and 'Age':")
    # A. Historical customer lookup for City
    known_cities = df.dropna(subset=["City"]).groupby("Customer_ID")["City"].first().to_dict()
    filled_cities = 0
    for idx, row in df[df["City"].isnull()].iterrows():
        cid = row["Customer_ID"]
        if cid in known_cities:
            df.at[idx, "City"] = known_cities[cid]
            filled_cities += 1
    print(f"[Day 2] Backfilled {filled_cities} missing Cities from customer purchase history.")
    
    # Remaining missing Cities: impute with modal city
    mode_city = df["City"].mode()[0]
    remaining_city_nulls = df["City"].isnull().sum()
    df["City"] = df["City"].fillna(mode_city)
    print(f"[Day 2] Imputed remaining {remaining_city_nulls} missing Cities with modal value: '{mode_city}'.")
    
    # B. Historical customer lookup for Age
    known_ages = df.dropna(subset=["Age"]).groupby("Customer_ID")["Age"].first().to_dict()
    filled_ages = 0
    for idx, row in df[df["Age"].isnull()].iterrows():
        cid = row["Customer_ID"]
        if cid in known_ages:
            df.at[idx, "Age"] = known_ages[cid]
            filled_ages += 1
    print(f"[Day 2] Backfilled {filled_ages} missing Ages from customer history.")
    
    # Remaining missing Ages: impute with median age by Gender
    median_age_gender = df.groupby("Gender")["Age"].transform("median")
    remaining_age_nulls = df["Age"].isnull().sum()
    df["Age"] = df["Age"].fillna(median_age_gender).round().astype(int)
    print(f"[Day 2] Imputed remaining {remaining_age_nulls} missing Ages with Gender-based median. Age cast to integer.")
    
    # Day 2: Step 2.4 - Primary Key & Duplicate Order_ID Collision Resolution
    # Create a unique surrogate Order_Key while preserving raw Order_ID for traceability
    print("\n[Day 2] Resolving Order_ID collisions with unique surrogate keys...")
    df["Order_Key"] = [f"ORDK_{i+1:05d}" for i in range(len(df))]
    
    # Day 2: Step 2.5 - Feature Engineering
    print("\n[Day 2] Engineering Temporal, Demographic, and Business Features:")
    
    # Temporal Features
    df["Year"] = df["Order_Date"].dt.year
    df["Month"] = df["Order_Date"].dt.month
    df["Month_Name"] = df["Order_Date"].dt.strftime("%b")
    df["Quarter"] = "Q" + df["Order_Date"].dt.quarter.astype(str)
    df["Day_of_Week"] = df["Order_Date"].dt.dayofweek # 0=Monday, 6=Sunday
    df["Day_Name"] = df["Order_Date"].dt.strftime("%A")
    df["Is_Weekend"] = df["Day_of_Week"].isin([5, 6]).astype(int)
    df["Year_Month"] = df["Order_Date"].dt.strftime("%Y-%m")
    
    # Demographic Features
    age_bins = [0, 24, 39, 54, 120]
    age_labels = ["Under 25 (Gen Z)", "25-39 (Millennial)", "40-54 (Gen X)", "55+ (Boomer/Senior)"]
    df["Age_Group"] = pd.cut(df["Age"], bins=age_bins, labels=age_labels, right=True)
    
    # Business Value Tiers
    sales_bins = [0, 50000, 150000, 300000, np.inf]
    sales_labels = ["Low (< ₹50k)", "Medium (₹50k-₹150k)", "High (₹150k-₹300k)", "Premium (> ₹300k)"]
    df["Order_Value_Tier"] = pd.cut(df["Total_Sales"], bins=sales_bins, labels=sales_labels, right=True)
    
    # Day 2: Step 2.6 - Verification of Cleaned Dataset
    print(f"[Day 2] Missing values remaining across all columns: {df.isnull().sum().sum()}")
    print("[Day 2] Cleaned columns list:", df.columns.tolist())
    
    # Day 2: Step 2.7 - Export Cleaned Dataset
    os.makedirs("data/processed", exist_ok=True)
    cleaned_path = "data/processed/sales_dataset_cleaned.csv"
    df.to_csv(cleaned_path, index=False)
    print(f"[Day 2] Cleaned and feature-engineered dataset saved to: {cleaned_path}")
    
    print("\n" + "=" * 80)
    print("[DAY 2 COMPLETE] Data Cleaning, Imputation & Feature Engineering completed.")
    print("=" * 80)
    return df

if __name__ == "__main__":
    run_day_02_cleaning()
