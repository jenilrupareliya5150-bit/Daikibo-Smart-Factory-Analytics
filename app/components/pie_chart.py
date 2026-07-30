import plotly.express as px
import streamlit as st


def show_prediction_pie(healthy, unhealthy):

    fig = px.pie(
        names=["Healthy", "Unhealthy"],
        values=[healthy, unhealthy],
        title="Machine Health Distribution",
        hole=0.45,
    )

    fig.update_traces(
        textinfo="percent+label"
    )

    fig.update_layout(
        height=450
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )