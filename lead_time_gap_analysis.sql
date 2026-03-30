-- =============================================================================
-- Lead-Time Gap Analysis: Identifying High-Risk Regions in the Supply Chain
-- Dataset: DataCoSupplyChainDataset.csv
-- Database: SQLite (via sqliteonline.com)
-- =============================================================================
--
-- Column Mapping (sqliteonline.com imports CSV columns as c1, c2, c3, ...):
--   c2  = Days for shipping (real)
--   c3  = Days for shipment (scheduled)
--   c40 = Order Profit Per Order
--   c41 = Order Region
--   c53 = Shipping Mode
--
-- Step 1: Calculate the Lead-Time Gap per order
--         Lead-Time Gap = c2 (real) - c3 (scheduled)
--         A positive gap means the shipment was LATE (real > scheduled).
--
-- Step 2: Group by Order Region (c41) and Shipping Mode (c53)
--
-- Step 3: Compute:
--           • Avg_Lead_Time_Gap   — average delay across all orders in the group
--           • Total_Profit_At_Risk — sum of profit only for LATE orders (gap > 0)
--
-- Step 4: Order by highest average delay and return the Top 5

SELECT
    c41                                             AS Order_Region,
    c53                                             AS Shipping_Mode,
    ROUND(
        AVG(
            CAST(c2 AS FLOAT)
          - CAST(c3 AS FLOAT)
        ), 2
    )                                               AS Avg_Lead_Time_Gap,
    ROUND(
        SUM(
            CASE
                WHEN (CAST(c2 AS FLOAT) - CAST(c3 AS FLOAT)) > 0
                THEN CAST(c40 AS FLOAT)
                ELSE 0
            END
        ), 2
    )                                               AS Total_Profit_At_Risk,
    COUNT(*)                                        AS Total_Orders
FROM
    DataCoSupplyChainDataset
GROUP BY
    c41,
    c53
ORDER BY
    Avg_Lead_Time_Gap DESC
LIMIT 5;
