import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# -----------------------------
# 1. Load the dataset
# -----------------------------

def load_data(file_path):
    """Load sales data from a CSV file."""
    df = pd.read_csv(file_path)
    return df


# -----------------------------
# 2. Clean the dataset
# -----------------------------

def clean_data(df):
    """Clean and prepare sales data for analysis."""

    df["Order Date"] = pd.to_datetime(df["Order Date"])

    df["Revenue"] = df["Quantity"] * df["Unit Price"]

    df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

    df = df.dropna()

    return df


# -----------------------------
# 3. Sales KPIs
# -----------------------------

def calculate_kpis(df):
    """Calculate important business KPIs."""

    total_revenue = df["Revenue"].sum()
    total_orders = df["Order ID"].nunique()
    total_customers = df["Customer ID"].nunique()
    average_order_value = total_revenue / total_orders

    print("SALES PERFORMANCE KPIs")
    print("-" * 30)
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print(f"Total Orders: {total_orders}")
    print(f"Total Customers: {total_customers}")
    print(f"Average Order Value: ${average_order_value:,.2f}")


# -----------------------------
# 4. Monthly sales trend
# -----------------------------

def monthly_sales(df):
    """Analyze revenue by month."""

    monthly = df.groupby("Month")["Revenue"].sum().reset_index()

    plt.figure(figsize=(10, 5))
    plt.plot(monthly["Month"], monthly["Revenue"], marker="o")
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.tight_layout()

    Path("outputs/charts").mkdir(parents=True, exist_ok=True)
    plt.savefig("outputs/charts/monthly_revenue_trend.png")
    plt.show()

    return monthly


# -----------------------------
# 5. Top products
# -----------------------------

def top_products(df):
    """Find the best-selling products by revenue."""

    products = (
        df.groupby("Product")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    plt.figure(figsize=(10, 5))
    products.plot(kind="bar")
    plt.title("Top 10 Products by Revenue")
    plt.xlabel("Product")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("outputs/charts/top_products.png")
    plt.show()

    return products


# -----------------------------
# 6. Top regions
# -----------------------------

def sales_by_region(df):
    """Analyze sales performance by region."""

    regions = (
        df.groupby("Region")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(8, 5))
    regions.plot(kind="bar")
    plt.title("Revenue by Region")
    plt.xlabel("Region")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("outputs/charts/revenue_by_region.png")
    plt.show()

    return regions


# -----------------------------
# 7. Main function
# -----------------------------

def main():
    file_path = "C:\\Users\\diego\\OneDrive\\Área de Trabalho\\python\\69_sales_data_science_project\\data\\sales_data.csv"

    df = load_data(file_path)
    df = clean_data(df)

    calculate_kpis(df)
    monthly_sales(df)
    top_products(df)
    sales_by_region(df)

    print("\nAnalysis completed successfully.")


if __name__ == "__main__":
    main()