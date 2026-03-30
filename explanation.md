
# **Project Guide: Global Supply Chain Stress Test & Lead-Time Optimization**

## **1. Project Overview**
* **The Problem:** Unpredictable shipping delays (Lead-Time Variance) in global logistics were causing frequent stock-outs and customer dissatisfaction.
* **The Data:** Analyzed the **DataCo Smart Supply Chain Dataset** (180,519 records) to identify systemic bottlenecks.
* **The Goal:** Transition from "reactive" inventory management to "predictive" optimization by calculating precise Safety Stock levels and Reorder Points.

---

## **2. Key Operational Definitions**

### **A. Lead-Time Analysis (The "Diagnosis")**
* **Lead Time:** The total time elapsed from order placement to final delivery.
* **Scheduled Lead Time:** The delivery duration promised to the customer (e.g., 3 days).
* **Real Lead Time:** The actual time the shipment took to arrive.
* **Lead-Time Gap:** (Real - Scheduled). A positive number indicates a **late delivery**.
* **Standard Deviation (Std Dev) of Lead Time:** A statistical measure of **unpredictability**. A high Std Dev means the shipping method is unreliable and prone to large "swings" in delivery dates.

### **B. Inventory Optimization (The "Cure")**
* **Average Daily Demand:** The average number of units sold per day for a specific category.
* **Service Level (Z-Score):** The probability of NOT running out of stock. A 95% service level (Z = 1.645) is the industry standard for balancing cost and availability.
* **Safety Stock (Buffer):** The "Insurance Policy" inventory held to protect against Lead-Time Variance.
    * *Formula used:* $Z \times \sigma_{LT} \times \text{Avg Demand}$
* **Reorder Point (ROP):** The specific inventory level that triggers a new purchase order.
    * *Formula used:* $(\text{Demand} \times \text{Lead Time}) + \text{Safety Stock}$

---

## **3. Critical Findings (The Evidence)**

| Metric | Result | Business Insight |
| :--- | :--- | :--- |
| **High-Risk Shipping** | Second Class | Systemic delays across all 5 top-risk regions. |
| **Top Risk Region** | Western Europe | **$97,857.63** of profit at risk due to delays. |
| **Avg. Delay Gap** | +2.06 Days | Customers in Western Europe wait 2 days longer than promised. |
| **Highest Risk Category** | Tennis & Racquet | High variance (1.41) requires **10 units** of Safety Stock. |

---

## **4. Technical Workflow (Step-by-Step)**

1.  **Exploratory Data Analysis (SQL):** Queried 180k rows to isolate regions where the `Lead-Time Gap` was highest. Discovered Western Europe as the primary financial risk.
2.  **Predictive Modeling (Python):** Applied a 95% service level model using `Pandas` and `Numpy` to calculate the mathematical "Safety Buffer" required for each product category.
3.  **Visual Storytelling (Tableau):** Created a "Profit at Risk" heatmap and an "Inventory Health" dashboard to provide leadership with real-time visibility into stock-out risks.

---

## **5. How to explain this in an Interview**

**Question: "Tell me about a time you solved a complex business problem using data."**
> "I noticed our supply chain was losing money due to shipping delays, so I performed a stress test on 180,000 logistics records. Using **SQL**, I quantified **$97k of profit-at-risk** in Western Europe where shipments were consistently 2 days late. I then built a **Python** model to recalculate our **Reorder Points**. For example, in the 'Tennis & Racquet' category, I increased the reorder trigger from 13 to 23 units. This 10-unit **Safety Stock** buffer protected our revenue and ensured a 95% service level despite shipping volatility."
