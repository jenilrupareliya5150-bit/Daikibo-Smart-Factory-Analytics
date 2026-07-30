import streamlit as st

from components.gauge import show_gauge


def show_result(prediction, probability):
    """
    Display the prediction result card.

    Parameters
    ----------
    prediction : int
        0 = Healthy
        1 = Unhealthy

    probability : float
        Prediction confidence (0-100)
    """

    probability = float(probability)

    st.divider()

    st.subheader("🤖 Prediction Result")

    # Display Plotly Gauge
    show_gauge(probability)

    st.markdown("---")

    # =====================================================
    # HEALTHY MACHINE
    # =====================================================

    if prediction == 0:

        st.success("🟢 MACHINE STATUS : HEALTHY")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                label="Confidence",
                value=f"{probability:.2f}%"
            )

        with col2:
            st.metric(
                label="Risk Level",
                value="LOW 🟢"
            )

        st.success("""
### ✅ Recommendation

- Continue normal machine operation.
- No immediate maintenance required.
- Continue periodic monitoring.
- Machine is operating within normal conditions.
""")

    # =====================================================
    # UNHEALTHY MACHINE
    # =====================================================

    else:

        st.error("🔴 MACHINE STATUS : UNHEALTHY")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                label="Confidence",
                value=f"{probability:.2f}%"
            )

        with col2:
            st.metric(
                label="Risk Level",
                value="HIGH 🔴"
            )

        st.error("""
### ⚠ Recommendation

- Inspect the machine immediately.
- Schedule preventive maintenance.
- Investigate abnormal operating conditions.
- Avoid prolonged operation until inspection.
""")