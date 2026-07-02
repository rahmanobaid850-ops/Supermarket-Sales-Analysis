import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
st.set_page_config(
    page_title="Supermarket Sales Dashboard",
    page_icon="🛒",
    layout="wide"
)
st.title("🛒 Supermarket Sales Dashboard")
st.write("Interactive Sales Analysis Dashboard")
df = pd.read_csv("data/supermarket_sales.csv")
df["date"] = pd.to_datetime(df["date"])
df["time"] = pd.to_datetime(df["time"])
df["Month"] = df["date"].dt.month_name()

df["Day"] = df["date"].dt.day_name()

df["Hour"] = df["time"].dt.hour
st.sidebar.header("Filters")
branch = st.sidebar.multiselect(
    "Select Branch",
    options=df["branch"].unique(),
    default=df["branch"].unique()
)
city = st.sidebar.multiselect(
    "Select City",
    options=df["city"].unique(),
    default=df["city"].unique()
)
product = st.sidebar.multiselect(
    "Select Product",
    options=df["product_line"].unique(),
    default=df["product_line"].unique()
)
filtered_df = df[
    (df["branch"].isin(branch)) &
    (df["city"].isin(city)) &
    (df["product_line"].isin(product))
]
col1,col2,col3,col4 = st.columns(4)
col1.metric(
    "Revenue",
    f"${filtered_df['revenue'].sum():,.2f}"
)
col2.metric(
    "Transactions",
    filtered_df.shape[0]
)
col3.metric(
    "Quantity",
    filtered_df["quantity"].sum()
)
col4.metric(
    "Average Rating",
    round(filtered_df["rating"].mean(),2)
)
branch_sales = filtered_df.groupby("branch")["revenue"].sum().reset_index()

fig = px.bar(
    branch_sales,
    x="branch",
    y="revenue",
    color="branch",
    title="Revenue by Branch"
)

st.plotly_chart(fig, use_container_width=True)
city_sales = filtered_df.groupby("city")["revenue"].sum().reset_index()

fig = px.bar(
    city_sales,
    x="city",
    y="revenue",
    color="city",
    title="Revenue by City"
)

st.plotly_chart(fig, use_container_width=True)
product_sales = filtered_df.groupby("product_line")["revenue"].sum().reset_index()

fig = px.bar(
    product_sales,
    x="product_line",
    y="revenue",
    color="product_line",
    title="Revenue by Product Line"
)

st.plotly_chart(fig, use_container_width=True)
fig = px.pie(
    filtered_df,
    names="payment_method",
    title="Payment Methods"
)

st.plotly_chart(fig)
fig = px.pie(
    filtered_df,
    names="customer_type",
    title="Customer Type"
)

st.plotly_chart(fig)
fig = px.histogram(
    filtered_df,
    x="gender_customer",
    color="gender_customer",
    title="Gender Distribution"
)

st.plotly_chart(fig)
monthly = filtered_df.groupby("Month")["revenue"].sum().reset_index()

fig = px.line(
    monthly,
    x="Month",
    y="revenue",
    markers=True,
    title="Monthly Revenue"
)

st.plotly_chart(fig, use_container_width=True)
hourly = filtered_df.groupby("Hour")["revenue"].sum().reset_index()

fig = px.line(
    hourly,
    x="Hour",
    y="revenue",
    markers=True,
    title="Hourly Revenue"
)

st.plotly_chart(fig, use_container_width=True)
corr = filtered_df.select_dtypes(include="number").corr()

fig = px.imshow(
    corr,
    text_auto=True,
    aspect="auto",
    title="Correlation Heatmap"
)

st.plotly_chart(fig, use_container_width=True)
st.subheader("Dataset")

st.dataframe(filtered_df)
csv = filtered_df.to_csv(index=False)

st.download_button(
    label="Download Filtered Data",
    data=csv,
    file_name="filtered_sales.csv",
    mime="text/csv"
)
