import streamlit as st
import plotly.graph_objects as go


def feature_importance_chart():

    features = [
        "Temperature",
        "Hour",
        "Minutes",
        "Device Type",
        "Day",
        "Area",
        "City",
        "Country",
        "Day of Week",
    ]

    importance = [
        0.29,
        0.18,
        0.14,
        0.11,
        0.09,
        0.07,
        0.06,
        0.04,
        0.02,
    ]

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=importance,
            y=features,
            orientation="h",
            text=[f"{i:.2f}" for i in importance],
            textposition="outside",
        )
    )

    fig.update_layout(
        title="Feature Importance",
        xaxis_title="Importance Score",
        yaxis_title="Features",
        height=500,
        template="plotly_dark",
        margin=dict(l=20, r=20, t=60, b=20),
        yaxis=dict(
            autorange="reversed"
        ),
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )


def model_metrics_chart():

    metrics = [
        "Accuracy",
        "Precision",
        "Recall",
        "F1 Score",
        "ROC-AUC",
    ]

    values = [
        96.84,
        95.61,
        81.23,
        87.91,
        95.08,
    ]

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=metrics,
            y=values,
            text=[f"{v:.2f}%" for v in values],
            textposition="outside",
        )
    )

    fig.update_layout(
        title="Model Performance Metrics",
        yaxis_title="Score (%)",
        yaxis_range=[0, 100],
        height=420,
        template="plotly_dark",
        margin=dict(l=20, r=20, t=60, b=20),
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )