"""
Sales Dashboard
A Streamlit app for exploring revenue, profit, and sales performance.

Run with:
    streamlit run app.py
"""

import pandas as pd
import streamlit as st
import plotly.express as px

from utils.data import load_data
from utils.metrics import (
    compute_kpis,
    sales_by_region,
    sales_by_category,
    monthly_trend,
    top_products,
)

# ------------------------------------------------------------------
# Page config
# ------------------------------------------------------------------
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Sales Performance Dashboard")
st.caption("Revenue, profit, and sales trends across regions, categories, and products.")

# ------------------------------------------------------------------
# Data loading
# ------------------------------------------------------------------
with st.sidebar:
    st.header("Data Source")
    uploaded_file = st.file_uploader(
        "Upload a CSV (Date, Region, Category, Product, Units, Revenue, Cost, Profit)",
        type=["csv"],
    )
    st.caption("No file uploaded? Sample data is generated automatically.")

df = load_data(uploaded_file)
df["Date"] = pd.to_datetime(df["Date"])

# ------------------------------------------------------------------
# Sidebar filters
# ------------------------------------------------------------------
st.sidebar.header("Filters")

min_date, max_date = df["Date"].min(), df["Date"].max()
date_range = st.sidebar.date_input(
    "Date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

regions = st.sidebar.multiselect(
    "Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique()),
)
categories = st.sidebar.multiselect(
    "Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique()),
)
products = st.sidebar.multiselect(
    "Product",
    options=sorted(df["Product"].unique()),
    default=sorted(df["Product"].unique()),
)

if st.sidebar.button("Reset filters"):
    st.rerun()

# Apply filters
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

filtered_df = df[
    (df["Date"] >= pd.Timestamp(start_date))
    & (df["Date"] <= pd.Timestamp(end_date))
    & (df["Region"].isin(regions))
    & (df["Category"].isin(categories))
    & (df["Product"].isin(products))
]

if filtered_df.empty:
    st.warning("No data matches the selected filters. Adjust your filters and try again.")
    st.stop()

# ------------------------------------------------------------------
# KPIs
# ------------------------------------------------------------------
kpis = compute_kpis(filtered_df)

col1, col2, col3, col4 = st.columns(4)
col1.metric("💰 Total Revenue", f"${kpis['total_revenue']:,.0f}")
col2.metric("📈 Total Profit", f"${kpis['total_profit']:,.0f}", f"{kpis['margin']:.1f}% margin")
col3.metric("📦 Units Sold", f"{kpis['total_units']:,.0f}")
col4.metric("🧾 Avg Order Value", f"${kpis['avg_order_value']:,.2f}")

st.divider()

# ------------------------------------------------------------------
# Sales by Region & Category
# ------------------------------------------------------------------
left, right = st.columns(2)

with left:
    st.subheader("Sales by Region")
    region_df = sales_by_region(filtered_df)
    fig_region = px.bar(
        region_df,
        x="Region",
        y="Revenue",
        color="Region",
        text_auto=".2s",
        title="Revenue by Region",
    )
    fig_region.update_layout(showlegend=False)
    st.plotly_chart(fig_region, use_container_width=True)

with right:
    st.subheader("Sales by Category")
    category_df = sales_by_category(filtered_df)
    fig_category = px.pie(
        category_df,
        names="Category",
        values="Revenue",
        title="Revenue Share by Category",
        hole=0.4,
    )
    st.plotly_chart(fig_category, use_container_width=True)

# ------------------------------------------------------------------
# Monthly Trend
# ------------------------------------------------------------------
st.subheader("Monthly Revenue & Profit Trend")
trend_df = monthly_trend(filtered_df)
fig_trend = px.line(
    trend_df,
    x="Month",
    y=["Revenue", "Profit"],
    markers=True,
    title="Monthly Trend",
)
fig_trend.update_layout(yaxis_title="Amount ($)", legend_title="Metric")
st.plotly_chart(fig_trend, use_container_width=True)

# ------------------------------------------------------------------
# Top Products
# ------------------------------------------------------------------
st.subheader("Top Products by Revenue")
top_n = st.slider("Number of top products to show", min_value=5, max_value=20, value=10)
top_df = top_products(filtered_df, n=top_n)

fig_top = px.bar(
    top_df.sort_values("Revenue"),
    x="Revenue",
    y="Product",
    orientation="h",
    color="Profit",
    color_continuous_scale="Blues",
    title=f"Top {top_n} Products",
)
st.plotly_chart(fig_top, use_container_width=True)

with st.expander("View underlying data table"):
    st.dataframe(top_df, use_container_width=True)

st.divider()

# ------------------------------------------------------------------
# Raw data
# ------------------------------------------------------------------
with st.expander("View filtered raw data"):
    st.dataframe(filtered_df, use_container_width=True)
    csv = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download filtered data as CSV",
        data=csv,
        file_name="filtered_sales_data.csv",
        mime="text/csv",
    )
