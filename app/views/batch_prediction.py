import joblib
import pandas as pd
import streamlit as st

from components.pie_chart import show_prediction_pie


def show_batch_prediction():

    st.title("📂 Batch Prediction")

    st.caption(
        "Upload a CSV file to predict machine health for multiple records."
    )

    st.divider()

    # =====================================================
    # Load Model
    # =====================================================

    try:
        model = joblib.load("models/catboost_model.pkl")
        preprocessor = joblib.load("models/preprocessor.pkl")

    except Exception as e:
        st.error("Unable to load model.")
        st.exception(e)
        return

    # =====================================================
    # Upload CSV
    # =====================================================

    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=["csv"],
    )

    if uploaded_file is None:
        st.info("Upload a CSV file to begin batch prediction.")
        return

    # =====================================================
    # Read CSV
    # =====================================================

    try:
        df = pd.read_csv(uploaded_file)

    except Exception as e:
        st.error("Unable to read CSV file.")
        st.exception(e)
        return

    st.subheader("📋 Dataset Preview")

    st.dataframe(df, use_container_width=True)

    st.divider()

    # =====================================================
    # Predict Button
    # =====================================================

    if st.button("🚀 Run Prediction", use_container_width=True):

        with st.spinner("Predicting..."):

            try:

                transformed = preprocessor.transform(df)

                prediction = model.predict(transformed)

                probability = model.predict_proba(transformed).max(axis=1)

                result = df.copy()

                result["Prediction"] = [
                    "Healthy" if x == 0 else "Unhealthy"
                    for x in prediction
                ]

                result["Confidence"] = (
                    probability * 100
                ).round(2)

            except Exception as e:

                st.error("Prediction failed.")
                st.exception(e)
                return

        st.success("Prediction completed successfully!")

        st.divider()

        # =====================================================
        # Summary Cards
        # =====================================================

        healthy = (result["Prediction"] == "Healthy").sum()
        unhealthy = (result["Prediction"] == "Unhealthy").sum()

        avg_conf = result["Confidence"].mean()

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric(
                "Healthy",
                healthy,
            )

        with c2:
            st.metric(
                "Unhealthy",
                unhealthy,
            )

        with c3:
            st.metric(
                "Avg Confidence",
                f"{avg_conf:.2f}%",
            )

        st.divider()

        # =====================================================
        # Pie Chart
        # =====================================================

        st.subheader("🥧 Prediction Distribution")

        show_prediction_pie(
            healthy,
            unhealthy,
        )

        st.divider()

        # =====================================================
        # Results
        # =====================================================

        st.subheader("📄 Prediction Results")

        st.dataframe(
            result,
            use_container_width=True,
        )

        st.download_button(
            "⬇ Download Predictions",
            data=result.to_csv(index=False),
            file_name="predictions.csv",
            mime="text/csv",
            use_container_width=True,
        )