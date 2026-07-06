import streamlit as st
import pandas as pd
import plotly.express as px

from config import *

from components.dashboard import *



st.set_page_config(page_title=APP_TITLE,page_icon="📊",layout="wide",initial_sidebar_state="expanded")

st.sidebar.image(
    "https://img.icons8.com/fluency/96/dashboard-layout.png",
    width=80
)

forecast = pd.read_csv("data/forecast_results.csv")

customers = pd.read_csv("data/customer_rfm.csv")

inventory = pd.read_csv("data/inventory_optimization.csv")



latest_forecast = forecast["yhat"].iloc[-1]

customer_count = len(customers)

inventory_level = inventory["Current Inventory"].iloc[0]

recommended_order = inventory["Recommended Order"].iloc[0]



sidebar()

page_title(APP_TITLE, APP_SUBTITLE)

kpi_cards(

    latest_forecast,

    customer_count,

    inventory_level,

    recommended_order

)



left, right = st.columns([2,1])

with left:

    st.subheader("Business Overview")

    st.write("""

This dashboard integrates

• Demand Forecasting

• Customer Intelligence

• Inventory Optimization

• Executive Monitoring



""")

with right:

    st.subheader("Project Status")

    st.success("Forecasting")

    st.success("Segmentation")

    st.success("Inventory")

    st.success("Monitoring")

st.divider()



st.subheader("Forecast Trend")

chart = forecast.copy()

chart["Index"] = range(1, len(chart)+1)

fig = px.line(

    chart,

    x="Index",

    y="yhat",

    template=PLOT_THEME

)

fig.update_layout(

    height=450

)

st.plotly_chart(

    fig,

    use_container_width=True

)

st.divider()

st.subheader("Executive Summary")

st.info("""  This platform combines machine learning algorithms and data analysis to support retail decision making.



""")





