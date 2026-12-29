import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Society Power Dashboard")

@st.cache_data
def load_data():
    df = pd.read_csv("society_power.csv")
    df["month"] = pd.to_datetime(df["month"])
    return df

df = load_data()

# Fixed colour for each block
colors = {
    "A": "blue",
    "B": "green",
    "C": "orange",
    "D": "red"
}

# Select column
column = st.selectbox(
    "Select Data",
    ["units_kwh", "bill_inr"]
)

# Select block
block = st.radio(
    "Select Block",
    ["All", "A", "B", "C", "D"]
)

if block != "All":
    chart_data = df[df["block"] == block]
else:
    chart_data = df

# Plotly Line Chart
st.subheader("Monthly Power Consumption")

fig = px.line(
    chart_data,
    x="month",
    y=column,
    color="block",
    color_discrete_map=colors,
    title="Monthly Power Consumption by Block",
    labels={
        "month": "Month",
        "block": "Block",
        "units_kwh": "Units (kWh)",
        "bill_inr": "Bill (INR)"
    },
    hover_data=["month", "block", column]
)

st.plotly_chart(fig)

# Plotly Bar Chart
st.subheader("Total Units per Block")

block_total = (
    df.groupby("block")["units_kwh"]
    .sum()
    .reset_index()
    .sort_values("units_kwh", ascending=False)
)

bar_fig = px.bar(
    block_total,
    x="block",
    y="units_kwh",
    color="block",
    color_discrete_map=colors,
    title="Total Electricity Consumption by Block",
    labels={
        "block": "Block",
        "units_kwh": "Total Units (kWh)"
    }
)

st.plotly_chart(bar_fig)

# Native Area Chart
st.subheader("Society-wide Monthly Consumption")

monthly_total = df.groupby("month")["units_kwh"].sum()

st.area_chart(monthly_total)