import streamlit as st
import pandas as pd
import plotly.express as px


# Page Configuration

st.set_page_config(page_title="Demand Forecasting",page_icon="📈",layout="wide")


# Load Data

forecast = pd.read_csv("data/forecast_results.csv")
hybrid = pd.read_csv("data/hybrid_forecast.csv")
comparison = pd.read_csv("data/model_comparison.csv")


# Page Title

st.title("📈 Demand Forecasting Dashboard")
st.caption("Forecast future demand using Prophet and Hybrid Models")

st.divider()

latest_forecast = forecast["yhat"].iloc[-1]
highest_forecast = forecast["yhat"].max()
lowest_forecast = forecast["yhat"].min()
average_forecast = forecast["yhat"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Latest Forecast", f"{latest_forecast:,.0f}")
col2.metric("Maximum Forecast", f"{highest_forecast:,.0f}")
col3.metric("Minimum Forecast", f"{lowest_forecast:,.0f}")
col4.metric("Average Forecast", f"{average_forecast:,.0f}")

st.divider()

st.subheader("📈 Prophet Forecast")

fig = px.line(
    forecast,
    x="ds",
    y="yhat",
    template="plotly_dark",
    markers=True
)

fig.update_layout(
    height=500,
    xaxis_title="Date",
    yaxis_title="Forecasted Demand"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("🤖 Hybrid Forecast Comparison")

fig = px.line(
    hybrid,
    y=["Actual", "Prophet", "Hybrid"],
    template="plotly_dark"
)

fig.update_layout(height=500)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("📊 Model Performance")

fig = px.bar(
    comparison,
    x="Model",
    y="RMSE",
    color="Model",
    template="plotly_dark",
    text="RMSE"
)

fig.update_layout(height=450)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("🎛️ What-if Analysis")

adjustment = st.slider(
    "Increase Forecast (%)",
    -20,
    20,
    0
)

forecast["Adjusted"] = forecast["yhat"] * (1 + adjustment / 100)

fig = px.line(
    forecast,
    x="ds",
    y=["yhat", "Adjusted"],
    template="plotly_dark"
)

fig.update_layout(height=500)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("💡 Business Insights")

st.success(
    f"Average forecasted demand is {average_forecast:,.0f} units."
)

st.info(
    f"Highest predicted demand reaches {highest_forecast:,.0f} units."
)

st.warning(
    "Consider increasing inventory before demand peaks."
)
