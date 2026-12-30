# Project Report: E-commerce Customer Churn / Sales Trend Analysis

## 1. Objective
Analyze e-commerce transactions to identify valuable customer segments, product performance, regional performance, and revenue trends.

## 2. Dataset and tools
The bundled dataset is a synthetic educational transaction dataset. Python, Pandas, NumPy, Matplotlib, and Seaborn are used.

## 3. Feature engineering
- Convert `OrderDate` to a datetime value.
- Extract year, month, month name, weekday, and year-month.
- Calculate net `Revenue = Quantity × UnitPrice × (1 − DiscountRate)`.
- Create customer-level order count, total revenue, average order revenue, last order date, and recency in days.

## 4. Analysis methods
- Grouping and aggregation by customer segment, product, category, and region.
- Monthly revenue and order trend calculations.
- Month-over-month revenue percentage change.
- Pivot table of revenue by customer segment and region.
- Customer-level recency, frequency, and monetary-value features.

## 5. Business recommendations
Use the generated summaries to identify the highest-revenue segment and product categories. Potential actions:
1. Protect high-value/VIP customers with loyalty benefits and proactive service.
2. Encourage one-time/new customers to make a second purchase using relevant follow-up offers.
3. Review months with falling revenue and investigate seasonality, stock availability, campaigns, and pricing.
4. Allocate inventory and marketing budget toward consistently strong categories and regions.
5. Use customer recency and order frequency to flag customers who may need re-engagement.

## 6. Churn analysis limitation
This project calculates recency and purchase frequency as churn-risk indicators, but it does not prove that a customer has churned. A proper churn label requires a business-defined inactivity window (for example, no purchase for 90 days) and an observation period long enough to evaluate it.

## 7. Conclusion
The project demonstrates how transaction-level data can be transformed into business KPIs, segment summaries, pivot tables, trend measures, and visual insights that support practical decisions.
