import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = {
    "Product": [
        "Laptop", "Phone", "Mouse", "Keyboard", "Tablet",
        "Laptop", "Phone", "Mouse", "Monitor", "Keyboard",
        "Tablet", "Monitor"
    ],
    "Category": [
        "Electronics", "Electronics", "Accessories", "Accessories",
        "Electronics", "Electronics", "Electronics", "Accessories",
        "Electronics", "Accessories", "Electronics", "Electronics"
    ],
    "Price": [1200, 800, 25, 45, 500, 1200, 800, 25, 300, 45, 500, 300],
    "Quantity": [2, 5, 10, 6, 3, 1, 4, 8, 2, 5, 2, 4],
    "City": [
        "Tehran", "Shiraz", "Tehran", "Tabriz", "Shiraz",
        "Mashhad", "Tehran", "Tabriz", "Mashhad", "Shiraz",
        "Tehran", "Tabriz"
    ],
    "Date": [
        "2026-01-15", "2026-01-20", "2026-02-05", "2026-02-10",
        "2026-02-15", "2026-03-01", "2026-03-05", "2026-03-10",
        "2026-03-15", "2026-04-01", "2026-04-05", "2026-04-10"
    ]
}

# Data Preparation
df = pd.DataFrame(data)

df["Revenue"] = df["Price"] * df["Quantity"]
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month

# Data Analysis
product_sales = df.groupby("Product")["Revenue"].sum().sort_values()
city_sales = df.groupby("City")["Revenue"].sum().sort_values()
month_sales = df.groupby("Month")["Revenue"].sum()

# Dashboard Style
sns.set_theme(style="whitegrid", context="notebook")

fig, ax = plt.subplots(1, 3, figsize=(18, 6))

fig.suptitle(
    "SALES PERFORMANCE DASHBOARD",
    fontsize=20,
    fontweight="bold",
    y=1.04
)

# Chart 1: Revenue by Product
bars1 = ax[0].bar(
    product_sales.index,
    product_sales.values,
    color=sns.color_palette("Blues", len(product_sales)),
    edgecolor="white"
)

ax[0].set_title("Revenue by Product", fontsize=14, fontweight="bold")
ax[0].set_xlabel("Product")
ax[0].set_ylabel("Revenue")
ax[0].tick_params(axis="x", rotation=35)
ax[0].grid(axis="y", alpha=0.3)
ax[0].bar_label(bars1, fmt="%.0f", padding=3, fontsize=9)

# Chart 2: Revenue by City
bars2 = ax[1].barh(
    city_sales.index,
    city_sales.values,
    color=sns.color_palette("Oranges", len(city_sales)),
    edgecolor="white"
)

ax[1].set_title("Revenue by City", fontsize=14, fontweight="bold")
ax[1].set_xlabel("Revenue")
ax[1].set_ylabel("City")
ax[1].grid(axis="x", alpha=0.3)
ax[1].bar_label(bars2, fmt="%.0f", padding=3, fontsize=9)

# Chart 3: Monthly Revenue
ax[2].plot(
    month_sales.index,
    month_sales.values,
    marker="o",
    markersize=8,
    linewidth=2.5,
    color="green"
)

ax[2].fill_between(
    month_sales.index,
    month_sales.values,
    alpha=0.12,
    color="green"
)

ax[2].set_title("Monthly Revenue", fontsize=14, fontweight="bold")
ax[2].set_xlabel("Month")
ax[2].set_ylabel("Revenue")
ax[2].set_xticks(month_sales.index)
ax[2].grid(True, alpha=0.3)

# Dashboard Layout
for axis in ax:
    axis.spines["top"].set_visible(False)
    axis.spines["right"].set_visible(False)

plt.tight_layout()

# Save Dashboard
plt.savefig(
    "sales_dashboard.png",
    dpi=600,
    bbox_inches="tight"
)

plt.show()
