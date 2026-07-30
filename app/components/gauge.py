import plotly.graph_objects as go
import streamlit as st


def show_gauge(confidence):

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=confidence,
            number={"suffix": "%"},
            title={"text": "Prediction Confidence"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#2563eb"},
                "steps": [
                    {"range": [0, 50], "color": "#fecaca"},
                    {"range": [50, 80], "color": "#fde68a"},
                    {"range": [80, 100], "color": "#bbf7d0"},
                ],
                "threshold": {
                    "line": {"color": "red", "width": 4},
                    "value": confidence,
                },
            },
        )
    )

    fig.update_layout(
        height=350,
        margin=dict(l=20, r=20, t=50, b=20),
    )

    st.plotly_chart(fig, use_container_width=True)