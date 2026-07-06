import streamlit as st


def page_title(title, subtitle):

    st.title(title)

    st.caption(subtitle)

    st.divider()


def sidebar():

    st.sidebar.title("📊 Retail Pulse")

    st.sidebar.success("System Online")

    st.sidebar.divider()


    

    st.sidebar.divider()

    st.sidebar.info("Version 1.0")


def kpi_cards(forecast,
              customers,
              inventory,
              reorder):

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Forecast",
        f"{forecast:,.0f}"
    )

    c2.metric(
        "Customers",
        customers
    )

    c3.metric(
        "Inventory",
        f"{inventory:,.0f}"
    )

    c4.metric(
        "Reorder",
        f"{reorder:,.0f}"
    )

    st.divider()