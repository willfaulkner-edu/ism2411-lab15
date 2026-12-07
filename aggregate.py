# Self-Assessment
# 1. Yes, the titles and axis labels make the main takeaways clear quickly, though Q3's x-axis goes down to -2500 and Q4 shows decimal month numbers like 1.0 instead of whole numbers.
# 2. The South drove $605,454.95 in revenue, which is 37.5% above the average regional revenue. Month 12 drove $199,684.11 in revenue, which is 26.5% above the average monthly revenue. Order sizes have a mean of $409.32 and a median of $144.99, showing most orders are on the lower end while larger orders pull up the average.
# 3. Setting up Seaborn in VS Code and keeping all chart labels, outputs, and file paths organized took extra care, so checking the charts and terminal output before pushing to GitHub helps.

# ISM2411 Lab 15 - Aggregate & Chart - Capstone warm-up
# Exercise 1
import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("data/clean_sales.csv")


region_revenue = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)
print(region_revenue)


plt.figure(figsize=(8, 5))
plt.bar(region_revenue["region"], region_revenue["revenue"], color="#2b6cb0")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.close()

top_row = region_revenue.iloc[0]
print(f"The {top_row['region']} region generated the highest revenue at ${top_row['revenue']:,.2f}.")

# The South region had the highest total revenue at $605,454.95.

# Exercise 2
# Q2: Monthly revenue trend
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
    .reset_index()
)
print(monthly_revenue)

avg_monthly_revenue = monthly_revenue["revenue"].mean()
peak_row = monthly_revenue.loc[monthly_revenue["revenue"].idxmax()]
peak_month = int(peak_row["month"])
pct_above_avg = ((peak_row["revenue"] - avg_monthly_revenue) / avg_monthly_revenue) * 100

plt.figure(figsize=(9, 5))
plt.plot(
    monthly_revenue["month"],
    monthly_revenue["revenue"],
    marker="o",
    color="#2b6cb0",
    linewidth=2,
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.close()

print(f"Month {peak_month} was {pct_above_avg:.1f}% above the average monthly revenue.")
# Month 12 (December) had the peak revenue and was 26.5% above the average monthly revenue.

# Exercise 3
# Q3: Order size distribution
mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="#2b6cb0", edgecolor="white")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.close()
# The distribution is right-skewed, so a business analyst should use the median ($144.99) instead of the mean ($409.32) for a typical order.

# Exercise 4
# Q4: How does revenue compare across regions each month?
region_month_rev = df.pivot_table(
    index="region",
    columns="month",
    values="revenue",
    aggfunc="sum",
    fill_value=0,
)

plt.figure(figsize=(10, 5))
plt.imshow(region_month_rev, aspect="auto", cmap="Blues")
plt.colorbar(label="Revenue ($)")
plt.title("Revenue by Region and Month")
plt.xlabel("Month")
plt.ylabel("Region")
plt.xticks(range(len(region_month_rev.columns)), region_month_rev.columns)
plt.yticks(range(len(region_month_rev.index)), region_month_rev.index)
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.close()

# A heatmap fits this question because it shows revenue across both region and month in one grid.

# execerise 5

import seaborn as sns

# Q1: Revenue by region (Seaborn version)
plt.figure(figsize=(8, 5))
sns.barplot(data=region_revenue, x="region", y="revenue", color="#2b6cb0")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.close()

# Seaborn gives cleaner default styling right out of the box.

# Exercise 6
# Q6: Multiple aggregations per region
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count"),
)
region_summary["avg_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)
print(region_summary)
# The South has the most orders (1,465), and the North has the highest average order value ($454.00).