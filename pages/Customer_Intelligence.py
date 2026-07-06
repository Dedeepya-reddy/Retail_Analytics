import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Customer Intelligence",
    page_icon="👥",
    layout="wide"
)

# Load Data
rfm = pd.read_csv("data/customer_rfm.csv")
segments = pd.read_csv("data/customer_segments.csv")
churn = pd.read_csv("data/churn_predictions.csv")

st.title("👥 Customer Intelligence Dashboard")
st.caption("Customer Segmentation • RFM Analysis • Churn Prediction")

st.divider()

total_customers = len(segments)

avg_recency = segments["Recency"].mean()

avg_frequency = segments["Frequency"].mean()

avg_monetary = segments["Monetary"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Customers", total_customers)

col2.metric("Avg Recency", f"{avg_recency:.1f}")

col3.metric("Avg Frequency", f"{avg_frequency:.1f}")

col4.metric("Avg Monetary", f"${avg_monetary:,.0f}")

st.divider()

st.subheader("📊 RFM Score Distribution")

fig = px.histogram(
    rfm,
    x="RFM_Score",
    nbins=10,
    template="plotly_dark",
    color="RFM_Score"
)

fig.update_layout(height=450)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("🎯 Customer Segmentation")

fig = px.scatter(
    segments,
    x="Frequency",
    y="Monetary",
    color="KMeansCluster",
    size="Recency",
    template="plotly_dark",
    hover_data=["RFM_Score"]
)

fig.update_layout(height=550)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("⚠️ Churn Prediction Summary")

predicted_churn = churn["Predicted"].sum()

actual_churn = churn["Actual"].sum()

c1, c2 = st.columns(2)

c1.metric(
    "Predicted Churn",
    int(predicted_churn)
)

c2.metric(
    "Actual Churn",
    int(actual_churn)
)
fig = px.bar(
    x=["Actual", "Predicted"],
    y=[actual_churn, predicted_churn],
    color=["Actual", "Predicted"],
    template="plotly_dark"
)

fig.update_layout(height=450)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("📋 Customer Segments")

st.dataframe(
    segments,
    use_container_width=True,
    height=350
)

st.divider()

st.subheader("💡 Business Insights")

largest_cluster = segments["KMeansCluster"].value_counts().idxmax()

largest_cluster_size = segments["KMeansCluster"].value_counts().max()

st.success(
    f"Largest customer segment: Cluster {largest_cluster} "
    f"with {largest_cluster_size} customers."
)

st.info(
    f"Average customer spends ${avg_monetary:,.0f}."
)

st.warning(
    "High Recency customers may require targeted marketing campaigns."
)

