import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_autorefresh import st_autorefresh

st.set_page_config(
    page_title="Operations Monitoring",
    page_icon="📊",
    layout="wide"
)

# Refresh every 10 seconds
st_autorefresh(interval=10000, key="monitor")

forecast = pd.read_csv("data/forecast_results.csv")
inventory = pd.read_csv("data/inventory_optimization.csv")
customers = pd.read_csv("data/customer_rfm.csv")

st.title("📊 Operations Monitoring")
st.caption("Real-Time Business Metrics & Alerts")

st.divider()

st.success("🟢 System Status : ONLINE")

st.write("Dashboard refreshes automatically every 10 seconds.")

st.divider()

latest_forecast = forecast["yhat"].iloc[-1]

current_inventory = inventory["Current Inventory"].iloc[0]

customer_count = len(customers)

alerts = 0

if current_inventory < inventory["Reorder Point"].iloc[0]:
    alerts += 1

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Forecast",
    f"{latest_forecast:,.0f}"
)

c2.metric(
    "Inventory",
    f"{current_inventory:,.0f}"
)

c3.metric(
    "Customers",
    customer_count
)

c4.metric(
    "Alerts",
    alerts
)

st.divider()

st.subheader("📈 Live Demand Forecast")

fig = px.line(
    forecast,
    x="ds",
    y="yhat",
    template="plotly_dark",
    markers=True
)

fig.update_layout(height=450)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

st.subheader("📦 Inventory Monitoring")

comparison = pd.DataFrame({

    "Metric":[
        "Current Inventory",
        "Reorder Point",
        "Safety Stock"
    ],

    "Value":[
        inventory["Current Inventory"].iloc[0],
        inventory["Reorder Point"].iloc[0],
        inventory["Safety Stock"].iloc[0]
    ]

})

fig = px.bar(

    comparison,

    x="Metric",

    y="Value",

    color="Metric",

    template="plotly_dark",

    text="Value"

)

fig.update_layout(height=450)

st.plotly_chart(
    fig,
    use_container_width=True
)
st.divider()

st.subheader("🚨 Alert Center")

if current_inventory < inventory["Reorder Point"].iloc[0]:

    st.error(
        "Inventory is below the reorder point."
    )

else:

    st.success(
        "Inventory levels are healthy."
    )

if latest_forecast > forecast["yhat"].mean():

    st.warning(
        "Demand is higher than average."
    )

else:

    st.info(
        "Demand is within the expected range."
    )

    st.divider()

st.subheader("📋 Latest Business Metrics")

summary = pd.DataFrame({

    "Metric":[

        "Forecast",

        "Current Inventory",

        "Safety Stock",

        "Customers"

    ],

    "Value":[

        latest_forecast,

        current_inventory,

        inventory["Safety Stock"].iloc[0],

        customer_count

    ]

})

st.dataframe(
    summary,
    use_container_width=True,
    hide_index=True
)

from datetime import datetime

st.divider()

st.caption(
    f"Last Updated: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"
)

