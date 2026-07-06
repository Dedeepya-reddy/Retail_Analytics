import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Inventory Optimization",
    page_icon="📦",
    layout="wide"
)

inventory = pd.read_csv("data/inventory_optimization.csv")

st.title("📦 Inventory Optimization Dashboard")
st.caption("Inventory Planning • Safety Stock • Reorder Recommendations")

st.divider()

avg_demand = inventory["Average Demand"].iloc[0]

demand_std = inventory["Demand Std"].iloc[0]

safety_stock = inventory["Safety Stock"].iloc[0]

reorder_point = inventory["Reorder Point"].iloc[0]

current_inventory = inventory["Current Inventory"].iloc[0]

recommended_order = inventory["Recommended Order"].iloc[0]

st.subheader("📊 Inventory KPIs")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Current Inventory",
    f"{current_inventory:,.0f}"
)

c2.metric(
    "Reorder Point",
    f"{reorder_point:,.0f}"
)

c3.metric(
    "Safety Stock",
    f"{safety_stock:,.0f}"
)

c4.metric(
    "Recommended Order",
    f"{recommended_order:,.0f}"
)

st.divider()

import plotly.graph_objects as go

st.subheader("📈 Inventory Health")

inventory_percent = (current_inventory / reorder_point) * 100

fig = go.Figure(go.Indicator(

    mode="gauge+number",

    value=inventory_percent,

    title={"text":"Inventory Health (%)"},

    gauge={

        "axis":{"range":[0,150]},

        "bar":{"color":"royalblue"},

        "steps":[

            {"range":[0,60],"color":"red"},

            {"range":[60,100],"color":"gold"},

            {"range":[100,150],"color":"green"}

        ]

    }

))

fig.update_layout(
    template="plotly_dark",
    height=350
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

st.subheader("🚦 Inventory Status")

ratio = current_inventory / reorder_point

if ratio >= 1:

    st.success("🟢 Inventory is Healthy")

elif ratio >= 0.8:

    st.warning("🟡 Inventory is Getting Low")

else:

    st.error("🔴 Immediate Replenishment Required")

    st.divider()

st.subheader("📊 Inventory Comparison")

comparison = {
    "Metric":[
        "Average Demand",
        "Safety Stock",
        "Current Inventory",
        "Reorder Point"
    ],
    "Value":[
        avg_demand,
        safety_stock,
        current_inventory,
        reorder_point
    ]
}

comparison = pd.DataFrame(comparison)

fig = px.bar(

    comparison,

    x="Metric",

    y="Value",

    color="Metric",

    text="Value",

    template="plotly_dark"

)

fig.update_traces(texttemplate="%{text:,.0f}")

fig.update_layout(height=500)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

st.subheader("📦 Inventory Composition")

composition = pd.DataFrame({

    "Category":[

        "Safety Stock",

        "Available Inventory"

    ],

    "Units":[

        safety_stock,

        current_inventory - safety_stock

    ]

})

fig = px.pie(

    composition,

    names="Category",

    values="Units",

    hole=0.6,

    template="plotly_dark"

)

fig.update_layout(height=450)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

st.subheader("🎛 Demand Simulator")

change = st.slider(

    "Demand Change (%)",

    -50,

    50,

    0

)

new_avg = avg_demand * (1 + change/100)

new_reorder = (new_avg*7) + safety_stock

st.metric(

    "New Reorder Point",

    f"{new_reorder:,.0f}"

)

fig = go.Figure()

fig.add_bar(

    x=["Current","Simulated"],

    y=[reorder_point,new_reorder]

)

fig.update_layout(

    template="plotly_dark",

    height=400

)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

st.subheader("💡 AI Recommendations")

if current_inventory < reorder_point:

    st.error(

        f"""
Immediate replenishment recommended.

Suggested order quantity:

**{recommended_order:,.0f} units**
"""

    )

else:

    st.success(

        "Inventory levels are sufficient."

    )

st.info(

f"""

Average Daily Demand

**{avg_demand:,.0f}**

Safety Stock

**{safety_stock:,.0f}**

Recommended Order

**{recommended_order:,.0f}**

"""

)

st.divider()

st.subheader("📋 Inventory Details")

st.dataframe(

    inventory,

    use_container_width=True,

    hide_index=True

)
