import streamlit as st

from components.sidebar import show_sidebar

from views.dashboard import show_dashboard
from views.single_prediction import show_single_prediction
from views.batch_prediction import show_batch_prediction
from views.model_insights import show_model_insights
from views.about import show_about


# -------------------------------------------------------
# Page Configuration
# -------------------------------------------------------

st.set_page_config(
    page_title="Daikibo Predictive Maintenance",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# -------------------------------------------------------
# Custom CSS
# -------------------------------------------------------

st.markdown(
    """
    <style>

    [data-testid="stAppViewContainer"]{
        background-color:#0B1120;
    }

    [data-testid="stSidebar"]{
        background-color:#111827;
    }

    .block-container{
        padding-top:2rem;
        padding-bottom:2rem;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# -------------------------------------------------------
# Sidebar
# -------------------------------------------------------

page = show_sidebar()


# -------------------------------------------------------
# Routing
# -------------------------------------------------------

if page == "Dashboard":
    show_dashboard()

elif page == "Single Prediction":
    show_single_prediction()

elif page == "Batch Prediction":
    show_batch_prediction()

elif page == "Model Insights":
    show_model_insights()

elif page == "About":
    show_about()

else:
    st.error(f"Unknown page selected: {page}")