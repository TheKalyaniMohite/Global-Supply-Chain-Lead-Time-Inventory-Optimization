# Tableau Dashboard Guide — Global Supply Chain Stress Test

Click-by-click instructions for building 3 professional Operations Dashboard visualizations.

---

## Data Sources You Need

| Visualization | Data Source | File |
|---|---|---|
| Profit at Risk Heatmap | Raw dataset | `DataCoSupplyChainDataset.csv` |
| Safety Stock Scatter Plot | Python output | `Inventory_Optimization_Output.xlsx` |
| Reorder Point Tracker | Python output | `Inventory_Optimization_Output.xlsx` |

---

---

# Visualization 1: Profit at Risk Heatmap

**Goal:** Show leadership exactly where the $97K loss is concentrated — Western Europe should visually "pop" as the hotspot.

---

## Step 1 — Connect to Data

1. Open **Tableau Desktop**
2. Click **Connect** → **Text file** → select `DataCoSupplyChainDataset.csv`
3. Tableau will load a preview. Verify you see columns like `Order Region`, `Shipping Mode`, `Days For Shipping Real`, etc.
4. Click **Sheet 1** at the bottom to go to the worksheet

---

## Step 2 — Create Calculated Fields

You need 2 calculated fields before building the chart.

### Calculated Field 1: Lead-Time Gap

1. Click **Analysis** menu → **Create Calculated Field...**
2. Name: `Lead-Time Gap`
3. Formula:
```
[Days For Shipping Real] - [Days For Shipment Scheduled]
```
4. Click **OK**

### Calculated Field 2: Profit at Risk

1. Click **Analysis** menu → **Create Calculated Field...**
2. Name: `Profit at Risk`
3. Formula:
```
IF [Lead-Time Gap] > 0
THEN [Order Profit Per Order]
ELSE 0
END
```
4. Click **OK**

---

## Step 3 — Build the Heatmap

### Rows & Columns

1. Drag **`Order Region`** → **Rows** shelf
2. Drag **`Shipping Mode`** → **Columns** shelf

### Marks

3. In the **Marks** card, change the dropdown from **Automatic** to **Square**
4. Drag **`Profit at Risk`** → **Color** on the Marks card
   - It should automatically aggregate as `SUM(Profit at Risk)`
5. Drag **`Profit at Risk`** → **Label** on the Marks card
   - It should show `SUM(Profit at Risk)` as a label on each square
6. Drag **`Profit at Risk`** → **Size** on the Marks card (optional — makes high-risk cells larger)

### Color Configuration

7. Click the **Color** legend on the right side (or click **Color** on the Marks card → **Edit Colors...**)
8. Change the palette:
   - Click the **Palette** dropdown → select **Red-Gold**  (or **Orange-Blue Diverging**)
   - Check **Reversed** so that **red = highest risk**
   - Alternatively: Click **Custom Diverging**, set:
     - Start: `#2ECC71` (green — low risk)
     - End: `#E74C3C` (red — high risk)
     - Center: `0`
9. Click **OK**

### Format the Labels

10. Click **Label** on the Marks card → check **Show mark labels**
11. Click the label text → **Format** → set to **Currency (Standard)**, 0 decimal places
12. This ensures labels show `$97,858` not `97857.63`

### Sort & Title

13. Right-click on **`Order Region`** in Rows → **Sort** → Sort By: **Field** → Field Name: `Profit at Risk` → Aggregation: `Sum` → Sort Order: **Descending**
14. Double-click the sheet tab at the bottom → rename to `Profit at Risk Heatmap`
15. Double-click the title area at the top → type:
```
Profit at Risk by Region & Shipping Mode
```

---

## Step 4 — Highlight Western Europe

16. Click on the **Western Europe / Second Class** cell in the heatmap
17. Right-click → **Annotate** → **Mark...**
18. In the text box, type:
```
⚠ HIGHEST RISK
<SUM(Profit at Risk)> at risk
```
19. Click **OK** → drag the annotation to a visible position
20. Right-click the annotation → **Format** → set font to **Bold, 11pt, Red**

---

## Final Result

You should see a heatmap where:
- **Rows** = regions (sorted by risk, Western Europe near top)
- **Columns** = shipping modes (Standard, Second, First, Same Day)
- **Color** = red gradient showing dollar-value risk
- **Western Europe + Second Class** is the most intense red cell with a `$97,858` label and annotation

---

---

# Visualization 2: Safety Stock vs. Variance Scatter Plot

**Goal:** Plot each product category to show which ones are the most "fragile" — high variability AND high safety stock needs.

---

## Step 1 — Connect to Data

1. In Tableau, click **Data** menu → **New Data Source**
2. Click **Microsoft Excel** → select `Inventory_Optimization_Output.xlsx`
3. Tableau will show the sheet — drag the sheet to the canvas area
4. Click **Sheet 2** tab at the bottom (or create a new sheet)

---

## Step 2 — Build the Scatter Plot

### Columns & Rows

1. Drag **`Std Dev Lead Time`** → **Columns** shelf
   - This becomes your **X-axis** (lead-time unpredictability)
2. Drag **`Safety Stock`** → **Rows** shelf
   - This becomes your **Y-axis** (buffer needed)

### Marks

3. In the **Marks** card, ensure the type is set to **Circle**
4. Drag **`Category Name`** → **Label** on the Marks card
   - Each dot is now labeled with its category name
5. Drag **`Safety Stock`** → **Color** on the Marks card
   - High safety stock categories will be darker/more intense
6. Drag **`Total Orders`** → **Size** on the Marks card
   - Larger bubbles = more orders (shows business volume)

### Color Configuration

7. Click **Color** on the Marks card → **Edit Colors...**
8. Palette: **Red-Gold** or **Orange-Red**
   - Highest safety stock = darkest red
9. Click **OK**
10. Click **Color** → adjust **Opacity** to **75%** and **Border** to a dark gray — this makes overlapping bubbles visible

### Formatting

11. Right-click the **X-axis** → **Edit Axis...**
    - Title: `Lead-Time Variability (Std Dev of Days)`
12. Right-click the **Y-axis** → **Edit Axis...**
    - Title: `Safety Stock Required (Units)`
13. Double-click the title → type:
```
Safety Stock vs. Lead-Time Variance by Category
```

---

## Step 3 — Add a Quadrant Reference Line (Optional but Impressive)

This divides the chart into 4 quadrants to identify "fragile" vs "stable" categories.

### Vertical Reference Line (Avg Std Dev)

14. Right-click the **X-axis** → **Add Reference Line...**
15. Settings:
    - Line: **Value** = `Average` of `Std Dev Lead Time`
    - Label: **Custom** → type `Avg Variability`
    - Line style: **Dashed**, color **Gray**
16. Click **OK**

### Horizontal Reference Line (Avg Safety Stock)

17. Right-click the **Y-axis** → **Add Reference Line...**
18. Settings:
    - Line: **Value** = `Average` of `Safety Stock`
    - Label: **Custom** → type `Avg Safety Stock`
    - Line style: **Dashed**, color **Gray**
19. Click **OK**

### Quadrant Interpretation

| Quadrant | Location | Meaning |
|---|---|---|
| **Top-Right** | High variance + High safety stock | ⚠ **Most fragile** — priority for intervention |
| **Top-Left** | Low variance + High safety stock | High demand, but predictable — monitor |
| **Bottom-Right** | High variance + Low safety stock | Risky but low volume — watch |
| **Bottom-Left** | Low variance + Low safety stock | ✅ Stable — no action needed |

---

## Step 4 — Add a Trend Line (Optional)

20. Right-click anywhere on the scatter plot → **Trend Lines** → **Show Trend Lines**
21. Default linear trend is fine — it shows the positive correlation between variability and safety stock

---

## Final Result

A bubble scatter plot where:
- **X-axis** = how unpredictable the lead time is (Std Dev)
- **Y-axis** = how much safety stock is needed
- **Bubble size** = order volume
- **Color** = safety stock intensity
- **Top-right corner** = the most fragile categories (Tennis & Racquet, Girls' Apparel)

---

---

# Visualization 3: Reorder Point Tracker (Bullet Chart)

**Goal:** Compare current inventory levels against calculated Reorder Points for each category. Shows at a glance which categories are BELOW their reorder threshold.

---

## Step 1 — Prepare the Data

The `Inventory_Optimization_Output.xlsx` has the calculated Reorder Points, but you need a **Current Inventory** column to compare against.

### Option A: Add Mock Data (for demo/portfolio)

1. Open `Inventory_Optimization_Output.xlsx` in Excel
2. Add a new column: **`Current_Inventory`**
3. Fill in realistic values — some ABOVE and some BELOW the Reorder Point to show contrast:

| Category Name | Reorder_Point | Current_Inventory |
|---|---|---|
| Tennis & Racquet | 22.64 | 15 |
| Accessories | 21.79 | 25 |
| Girls' Apparel | 19.39 | 12 |
| Women's Apparel | 19.25 | 22 |
| Cardio Equipment | 19.06 | 18 |
| Cleats | 19.05 | 10 |
| Boxing & MMA | 17.80 | 20 |
| Shop By Sport | 19.49 | 14 |
| Electronics | 18.15 | 19 |
| Indoor/Outdoor Games | 18.41 | 16 |

4. Save the file

### Option B: Use Real Inventory Data

If you have actual inventory data, join it with the output file on `Category Name`.

---

## Step 2 — Create a Calculated Field

1. In Tableau, make sure you're connected to the updated `Inventory_Optimization_Output.xlsx`
2. Click **Analysis** → **Create Calculated Field...**
3. Name: `Stock Status`
4. Formula:
```
IF [Current Inventory] >= [Reorder Point]
THEN "Above ROP ✓"
ELSE "Below ROP ⚠"
END
```
5. Click **OK**

---

## Step 3 — Build the Bullet Chart

### Rows & Columns

1. Drag **`Category Name`** → **Rows** shelf
2. Drag **`Reorder Point`** → **Columns** shelf
   - This creates a bar chart (one bar per category)

### Add Current Inventory as a Reference

3. Drag **`Current Inventory`** → **Columns** shelf (drop it to the RIGHT of `Reorder Point`)
   - You now have two bar charts side by side
4. Right-click **`Current Inventory`** on the Columns shelf → select **Dual Axis**
5. Right-click the **top axis** → **Synchronize Axis**
   - Both bars now share the same scale

### Style the Bars

6. Click the **`SUM(Reorder Point)`** marks card (first one):
   - Change mark type to **Bar**
   - Click **Color** → choose a **light gray** (e.g., `#D5D8DC`)
   - Click **Size** → drag to make the bar **wider** (this is the background/target bar)

7. Click the **`SUM(Current Inventory)`** marks card (second one):
   - Change mark type to **Bar**
   - Click **Size** → drag to make the bar **narrower** (this overlays on top of the gray bar)
   - Drag **`Stock Status`** → **Color** on this marks card
   - Edit colors:
     - `Above ROP ✓` → **Green** (`#27AE60`)
     - `Below ROP ⚠` → **Red** (`#E74C3C`)

### Add Labels

8. On the **`SUM(Current Inventory)`** marks card:
   - Drag **`Current Inventory`** → **Label**
   - Click **Label** → **Alignment** → set to **Right-aligned**

9. On the **`SUM(Reorder Point)`** marks card:
   - Drag **`Reorder Point`** → **Label**
   - Click **Label** → check **Show mark labels**
   - Format: add the text `ROP: ` before the value

### Sort & Title

10. Right-click **`Category Name`** in Rows → **Sort** → By: **Field** → `Reorder Point` → **Descending**
11. Double-click the title → type:
```
Inventory Health: Current Stock vs. Reorder Points
```
12. Right-click the **top axis** → **uncheck** "Show Header" (hides the duplicate axis)

---

## Step 4 — Add a Reference Line for Critical Threshold

13. Right-click the **bottom X-axis** → **Add Reference Line...**
14. Settings:
    - Scope: **Per Cell**
    - Value: **`Reorder Point`** (Sum)
    - Label: **None**
    - Line: **Dashed, Dark Red**
    - This adds a dashed line at each category's ROP
15. Click **OK**

---

## Final Result

A bullet chart where:
- **Gray background bar** = the Reorder Point (target/threshold)
- **Colored foreground bar** = Current Inventory
  - **Green** = above ROP (healthy)
  - **Red** = below ROP (needs immediate reorder)
- Categories are sorted by highest ROP at top
- At a glance, leadership sees which categories need action NOW

---

---

# Assembling the Dashboard

## Step 1 — Create a New Dashboard

1. Click **Dashboard** menu → **New Dashboard**
2. Set size: **Desktop (1920 × 1080)** or **Automatic**

## Step 2 — Layout

Drag sheets from the left panel to the dashboard canvas:

```
┌──────────────────────────────────────────────────┐
│         Profit at Risk Heatmap (top half)         │
├────────────────────────┬─────────────────────────┤
│  Safety Stock Scatter  │  Reorder Point Tracker  │
│    (bottom-left)       │    (bottom-right)        │
└────────────────────────┴─────────────────────────┘
```

1. Drag **Profit at Risk Heatmap** to the top
2. Drag **Safety Stock Scatter** to the bottom-left
3. Drag **Reorder Point Tracker** to the bottom-right

## Step 3 — Add a Dashboard Title

4. Check **Show Dashboard Title** at the bottom of the dashboard pane
5. Double-click the title → type:
```
Global Supply Chain Stress Test — Operations Dashboard
```
6. Format: **Bold, 18pt, Dark color**

## Step 4 — Add Interactivity (Filter Action)

7. Click **Dashboard** menu → **Actions...**
8. Click **Add Action** → **Filter**
9. Settings:
    - Source Sheet: `Profit at Risk Heatmap`
    - Target Sheets: `Safety Stock Scatter`, `Reorder Point Tracker`
    - Run action on: **Select**
    - Clearing: **Show all values**
10. Click **OK** → **OK**

Now when you click a region in the heatmap, the other two charts filter to that region's data.

## Step 5 — Final Polish

11. Hide any redundant titles or legends by right-clicking them → **Hide Title**
12. Add a **Text** object from the left panel → type a summary:
```
Key Finding: Western Europe's Second Class shipping has $97K at risk.
Action: Increase safety stock for top 10 fragile categories.
```
13. Format the text: **11pt, Dark Gray, Italic**

---

## Final Dashboard Checklist

- [ ] Heatmap clearly shows Western Europe as the hotspot
- [ ] Scatter plot identifies fragile categories in the top-right quadrant
- [ ] Bullet chart shows red/green stock health at a glance
- [ ] Filter action works — clicking heatmap filters other charts
- [ ] Dashboard title and summary text are visible
- [ ] All axes are labeled and formatted
- [ ] Color legends are clean and readable
