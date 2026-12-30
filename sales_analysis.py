"""
E-commerce Sales Trend Analysis
Run: python sales_analysis.py
Dependencies: pandas, numpy, matplotlib, seaborn
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parent
df = pd.read_csv(ROOT / "ecommerce_sales.csv")

# Parse dates and engineer useful business features
df["OrderDate"] = pd.to_datetime(df["OrderDate"], errors="coerce")
df = df.dropna(subset=["OrderDate", "OrderID", "CustomerID"])
df["Revenue"] = df["Quantity"] * df["UnitPrice"] * (1 - df["DiscountRate"])
df["Year"] = df["OrderDate"].dt.year
df["Month"] = df["OrderDate"].dt.month
df["MonthName"] = df["OrderDate"].dt.strftime("%b")
df["YearMonth"] = df["OrderDate"].dt.to_period("M").astype(str)
df["DayOfWeek"] = df["OrderDate"].dt.day_name()

# Overall KPIs
kpis = {
    "Orders": df["OrderID"].nunique(),
    "Customers": df["CustomerID"].nunique(),
    "Revenue": df["Revenue"].sum(),
    "Average order value": df.groupby("OrderID")["Revenue"].sum().mean(),
    "Units sold": df["Quantity"].sum(),
}
print("\\n=== BUSINESS KPIs ===")
for name, value in kpis.items():
    print(f"{name}: {value:,.2f}")

# Segment, category, region and product summaries
segment_summary = df.groupby("CustomerSegment").agg(
    Orders=("OrderID", "nunique"),
    Customers=("CustomerID", "nunique"),
    Revenue=("Revenue", "sum"),
    Units=("Quantity", "sum")
).sort_values("Revenue", ascending=False)
segment_summary["RevenueSharePct"] = 100 * segment_summary["Revenue"] / df["Revenue"].sum()

product_summary = df.groupby(["Category", "Product"]).agg(
    Orders=("OrderID", "nunique"), Revenue=("Revenue", "sum"),
    Units=("Quantity", "sum")
).sort_values("Revenue", ascending=False)

region_summary = df.groupby("Region").agg(
    Orders=("OrderID", "nunique"), Revenue=("Revenue", "sum")
).sort_values("Revenue", ascending=False)

monthly = df.groupby("YearMonth").agg(
    Revenue=("Revenue", "sum"), Orders=("OrderID", "nunique")
).reset_index()
monthly["RevenueMoM_Pct"] = monthly["Revenue"].pct_change() * 100

# Pivot table: revenue by customer segment and region
pivot = pd.pivot_table(
    df, index="CustomerSegment", columns="Region",
    values="Revenue", aggfunc="sum", fill_value=0, margins=True
)

# Customer-level feature table; recency and frequency are descriptive,
# not a predictive churn model.
snapshot = df["OrderDate"].max() + pd.Timedelta(days=1)
customer_features = df.groupby("CustomerID").agg(
    LastOrderDate=("OrderDate", "max"),
    OrderCount=("OrderID", "nunique"),
    TotalRevenue=("Revenue", "sum")
)
customer_features["RecencyDays"] = (snapshot - customer_features["LastOrderDate"]).dt.days
customer_features["AvgOrderRevenue"] = customer_features["TotalRevenue"] / customer_features["OrderCount"]
customer_features = customer_features.sort_values("TotalRevenue", ascending=False)

# Save analysis tables
segment_summary.to_csv(ROOT / "customer_segment_summary.csv")
product_summary.to_csv(ROOT / "product_performance.csv")
region_summary.to_csv(ROOT / "region_performance.csv")
monthly.to_csv(ROOT / "monthly_sales_trend.csv", index=False)
pivot.to_csv(ROOT / "segment_region_pivot.csv")
customer_features.to_csv(ROOT / "customer_features.csv")

sns.set_theme(style="whitegrid", palette="Set2")
# Monthly revenue trend
plt.figure(figsize=(11,5))
sns.lineplot(data=monthly, x="YearMonth", y="Revenue", marker="o")
plt.xticks(rotation=60, ha="right")
plt.title("Monthly E-commerce Revenue Trend", weight="bold")
plt.xlabel("Month"); plt.ylabel("Revenue")
plt.tight_layout(); plt.savefig(ROOT/"01_monthly_revenue_trend.png", dpi=160); plt.close()

# Customer segment revenue
plt.figure(figsize=(8,5))
sns.barplot(data=segment_summary.reset_index(), x="CustomerSegment", y="Revenue", hue="CustomerSegment", legend=False)
plt.title("Revenue by Customer Segment", weight="bold")
plt.xlabel("Customer segment"); plt.ylabel("Revenue")
plt.tight_layout(); plt.savefig(ROOT/"02_segment_revenue.png", dpi=160); plt.close()

# Category revenue
cat = df.groupby("Category", as_index=False)["Revenue"].sum().sort_values("Revenue", ascending=False)
plt.figure(figsize=(8,5))
sns.barplot(data=cat, x="Category", y="Revenue", hue="Category", legend=False)
plt.title("Revenue by Product Category", weight="bold")
plt.xlabel("Category"); plt.ylabel("Revenue"); plt.xticks(rotation=20)
plt.tight_layout(); plt.savefig(ROOT/"03_category_revenue.png", dpi=160); plt.close()

# Heatmap for segment-region pivot
plt.figure(figsize=(8,5))
sns.heatmap(pivot.drop(index="All", errors="ignore").drop(columns="All", errors="ignore"),
            annot=True, fmt=".0f", cmap="YlGnBu", linewidths=.5)
plt.title("Revenue Heatmap: Customer Segment vs Region", weight="bold")
plt.tight_layout(); plt.savefig(ROOT/"04_segment_region_heatmap.png", dpi=160); plt.close()

print("\\n=== CUSTOMER SEGMENT SUMMARY ===\\n", segment_summary.round(2))
print("\\n=== MONTHLY TREND (LATEST 6) ===\\n", monthly.tail(6).round(2).to_string(index=False))
print("\\n=== SEGMENT x REGION PIVOT ===\\n", pivot.round(2))
print("\\n=== TOP 10 CUSTOMERS ===\\n", customer_features.head(10).round(2))
print("\\nSaved CSV summaries and four PNG charts in the project folder.")
