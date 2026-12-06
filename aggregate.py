import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the cleaned dataset
df = pd.read_csv("data/clean_sales.csv")

# Inspect the dataset
print(df.head())
print(df.columns)
print(df.shape)

# Exercise 1: Revenue by Region
# Business Question: Which region generates the most revenue?
# ==========================================

by_region = df.groupby("region")["revenue"].sum().reset_index()

by_region = by_region.sort_values("revenue", ascending=False)

print("\nRevenue by Region:")
print(by_region)

plt.figure(figsize=(10, 5))
plt.bar(by_region["region"], by_region["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()

# The South region generated the highest total revenue
# at $605,454.95.

# Exercise 2: Monthly Revenue Trend
# Business Question: Which month generates the most revenue?
# ==========================================

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly = df.groupby("month")["revenue"].sum().reset_index()

print("\nMonthly Revenue:")
print(monthly)

# Calculate peak month and percentage above average
peak = monthly.loc[monthly["revenue"].idxmax()]
average = monthly["revenue"].mean()
percent_above = ((peak["revenue"] - average) / average) * 100

print("Peak month:", int(peak["month"]))
print(f"Peak revenue: ${peak['revenue']:,.2f}")
print(f"Average monthly revenue: ${average:,.2f}")
print(f"Percentage above average: {percent_above:.2f}%")

# Create line chart
plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"],
         marker="o", color="steelblue")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()

# December generated the highest monthly revenue at $199,684.11,
# which was 26.48% above the average monthly revenue.

# Exercise 3: Order Size Distribution
# Business Question: What is the typical order size?
# ==========================================

plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="revenue", bins=20,
             color="steelblue", kde=True)

plt.title("Order Size Distribution")
plt.xlabel("Revenue per Order ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()

# Calculate median and mean order size
print("\nOrder Size Distribution:")
print(f"Median order size: ${df['revenue'].median():,.2f}")
print(f"Mean order size: ${df['revenue'].mean():,.2f}")
#Right SKEWED WITH A MEAN OF $409.32 AND A MEDIAN OF $144.99.
#unusually large orders pull the mean upward.

# Exercise 4: Revenue by Product Category
# Business Question: Which product category generates
# the most revenue?
# ==========================================

# A bar chart is appropriate because it allows managers
# to compare revenue across different product categories.

by_category = df.groupby("product_category")["revenue"].sum().reset_index()

by_category = by_category.sort_values("revenue", ascending=False)

print("\nRevenue by Product Category:")
print(by_category)

plt.figure(figsize=(10, 5))
plt.bar(by_category["product_category"],
        by_category["revenue"], color="seagreen")

plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()

#Electronics that generated the highest revenue at 622,376.87

# Exercise 5: Seaborn Version
# Seaborn adds a smooth density curve which makes
# the distribution a lot more easier to interpret.

# Exercise 6: Multiple Aggregations
# ==========================================

summary = df.groupby("region").agg({
    "revenue": "sum",
    "order_id": "count"
}).reset_index()

summary = summary.rename(columns={
    "revenue": "total_revenue",
    "order_id": "order_count"
})

summary["average_order_value"] = (
    summary["total_revenue"] / summary["order_count"]
)

print("\nRegional Summary:")
print(summary)

print("\nRegion with most orders:")
print(summary.loc[summary["order_count"].idxmax()])

print("\nRegion with highest average order value:")
print(summary.loc[summary["average_order_value"].idxmax()])
