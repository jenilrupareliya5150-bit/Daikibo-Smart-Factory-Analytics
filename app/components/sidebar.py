import streamlit as st
from streamlit_option_menu import option_menu


def show_sidebar():

    with st.sidebar:

        st.title("⚙️ Daikibo AI")
        st.caption("Predictive Maintenance Dashboard")

        st.divider()

        page = option_menu(
            menu_title=None,
            options=[
                "Dashboard",
                "Single Prediction",
                "Batch Prediction",
                "Model Insights",
                "About"
            ],
            icons=[
                "house-fill",
                "activity",
                "upload",
                "bar-chart-fill",
                "info-circle-fill"
            ],
            default_index=0,
        )

        st.divider()

        st.success("✅ CatBoost Model Ready")

    return page