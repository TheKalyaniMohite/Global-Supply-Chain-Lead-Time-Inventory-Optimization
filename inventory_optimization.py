"""
Inventory Optimization: Safety Stock & Reorder Point Analysis
=============================================================
Region: Western Europe  |  Shipping Mode: Second Class
Goal: Prevent the ~$97K profit-at-risk identified in lead_time_gap_analysis.sql

Formulas (95% Service Level, Z = 1.645):
    Safety Stock  = Z × σ_LT × Avg_Daily_Demand
    Reorder Point = (Avg_Daily_Demand × Avg_Lead_Time) + Safety_Stock
"""

import pandas as pd
import numpy as np

# ── 1. Load the dataset ──────────────────────────────────────────────────────
df = pd.read_csv("DataCoSupplyChainDataset.csv", encoding="latin-1")

print("Dataset loaded:", df.shape[0], "rows,", df.shape[1], "columns\n")

# ── 2. Filter to the high-risk segment ───────────────────────────────────────
mask = (df["Order Region"] == "Western Europe") & (df["Shipping Mode"] == "Second Class")
filtered = df.loc[mask].copy()

print(f"Filtered to Western Europe + Second Class: {len(filtered)} orders\n")

# ── 3. Calculate metrics per Category ────────────────────────────────────────
Z = 1.645  # 95% service level

metrics = filtered.groupby("Category Name").agg(
    Avg_Daily_Demand=("Order Item Quantity", "mean"),
    Avg_Lead_Time=("Days for shipping (real)", "mean"),
    Std_Dev_Lead_Time=("Days for shipping (real)", "std"),
    Total_Orders=("Order Item Quantity", "count"),
).reset_index()

# ── 4. Calculate Safety Stock & Reorder Point ────────────────────────────────
metrics["Safety_Stock"] = Z * metrics["Std_Dev_Lead_Time"] * metrics["Avg_Daily_Demand"]
metrics["Reorder_Point"] = (metrics["Avg_Daily_Demand"] * metrics["Avg_Lead_Time"]) + metrics["Safety_Stock"]

# Round for readability
for col in ["Avg_Daily_Demand", "Avg_Lead_Time", "Std_Dev_Lead_Time", "Safety_Stock", "Reorder_Point"]:
    metrics[col] = metrics[col].round(2)

# ── 5. Sort and get Top 10 by Safety Stock ───────────────────────────────────
top10 = metrics.sort_values("Safety_Stock", ascending=False).head(10).reset_index(drop=True)
top10.index += 1  # 1-indexed ranking

# ── 6. Display results ──────────────────────────────────────────────────────
print("=" * 90)
print("TOP 10 CATEGORIES BY SAFETY STOCK — Western Europe, Second Class")
print("Service Level: 95% (Z = 1.645)")
print("=" * 90)
print()
print(top10.to_string())
print()

# ── 7. Interpretation ───────────────────────────────────────────────────────
example = top10.iloc[0]
print("-" * 90)
print("INTERPRETATION")
print("-" * 90)
print(f"""
The category '{example['Category Name']}' has the highest Safety Stock requirement 
of {example['Safety_Stock']} units.

Its Reorder Point is {example['Reorder_Point']} units, which means:

  → When warehouse inventory for '{example['Category Name']}' drops to 
    {example['Reorder_Point']} units, a new purchase order should be placed.

  → This ensures that during the {example['Avg_Lead_Time']}-day average shipping 
    window (plus a buffer for the {example['Std_Dev_Lead_Time']}-day variability), 
    there is a 95% chance of meeting customer demand without a stockout.

  → Without this buffer, late deliveries in this segment contribute to the 
    ~$97K profit at risk we identified in Part 1.
""")

# ── 8. Export to Excel ───────────────────────────────────────────────────────
output_file = "Inventory_Optimization_Output.xlsx"
top10.to_excel(output_file, index_label="Rank", sheet_name="Top 10 Safety Stock")
print(f"Results exported to: {output_file}")
