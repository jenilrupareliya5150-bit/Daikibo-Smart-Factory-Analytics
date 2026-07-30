import streamlit as st


def metric_card(title, value, icon="", description=""):

    with st.container(border=True):

        st.markdown(
            f"""
### {icon} {title}

# {value}

<small>{description}</small>
""",
            unsafe_allow_html=True,
        )