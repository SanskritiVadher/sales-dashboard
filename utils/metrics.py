"""
metrics.py
Helper functions to compute KPIs and aggregated tables from sales data.
"""

import pandas as pd


def compute_kpis(df: pd.DataFrame) -> dict:
    """Return a dict of headline KPIs."""
    total_revenue = df["Revenue"].sum()
    total_profit = df["Profit"].sum()
    total_units = df["Units"].sum()
    margin = (total_profit / total_revenue * 100) if total_revenue else 0
    avg_order_value = (total_revenue / len(df)) if len(df) else 0

    return {
        "total_revenue": total_revenue,
        "total_profit": total_profit,
        "total_units": total_units,
        "margin": margin,
        "avg_order_value": avg_order_value,
    }


def sales_by_region(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("Region", as_index=False)[["Revenue", "Profit"]]
        .sum()
        .sort_values("Revenue", ascending=False)
    )


def sales_by_category(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("Category", as_index=False)[["Revenue", "Profit"]]
        .sum()
        .sort_values("Revenue", ascending=False)
    )


def monthly_trend(df: pd.DataFrame) -> pd.DataFrame:
    trend = df.copy()
    trend["Month"] = trend["Date"].dt.to_period("M").dt.to_timestamp()
    return (
        trend.groupby("Month", as_index=False)[["Revenue", "Profit"]]
        .sum()
        .sort_values("Month")
    )


def top_products(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    return (
        df.groupby("Product", as_index=False)[["Revenue", "Profit", "Units"]]
        .sum()
        .sort_values("Revenue", ascending=False)
        .head(n)
    )
