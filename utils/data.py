"""
data.py
Handles sample sales data generation and loading.
"""

import pandas as pd
import numpy as np


REGIONS = ["North", "South", "East", "West", "Central"]
CATEGORIES = ["Electronics", "Furniture", "Clothing", "Groceries", "Toys"]
PRODUCTS = {
    "Electronics": ["Laptop", "Smartphone", "Headphones", "Tablet"],
    "Furniture": ["Sofa", "Chair", "Table", "Bookshelf"],
    "Clothing": ["Jacket", "T-Shirt", "Jeans", "Shoes"],
    "Groceries": ["Rice", "Coffee", "Snacks", "Beverages"],
    "Toys": ["Action Figure", "Puzzle", "Board Game", "Doll"],
}


def generate_sample_data(n_rows: int = 2000, seed: int = 42) -> pd.DataFrame:
    """Generate a synthetic sales dataset for demo purposes."""
    rng = np.random.default_rng(seed)

    dates = pd.date_range("2024-01-01", "2025-12-31", freq="D")
    records = []

    for _ in range(n_rows):
        date = rng.choice(dates)
        region = rng.choice(REGIONS)
        category = rng.choice(CATEGORIES)
        product = rng.choice(PRODUCTS[category])
        units = int(rng.integers(1, 50))
        unit_price = float(rng.uniform(10, 500))
        cost_price = unit_price * float(rng.uniform(0.5, 0.85))

        revenue = units * unit_price
        cost = units * cost_price
        profit = revenue - cost

        records.append(
            {
                "Date": pd.to_datetime(date),
                "Region": region,
                "Category": category,
                "Product": product,
                "Units": units,
                "Revenue": round(revenue, 2),
                "Cost": round(cost, 2),
                "Profit": round(profit, 2),
            }
        )

    df = pd.DataFrame(records).sort_values("Date").reset_index(drop=True)
    return df


def load_data(uploaded_file=None) -> pd.DataFrame:
    """Load data from an uploaded CSV, or fall back to generated sample data."""
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file, parse_dates=["Date"])
        return df
    return generate_sample_data()
