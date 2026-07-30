import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

from components.result_card import show_result


# ======================================================
# Load Model & Preprocessor
# ======================================================

BASE_DIR = Path(__file__).resolve().parents[2]

MODEL_PATH = BASE_DIR / "models" / "catboost_model.pkl"
PREPROCESSOR_PATH = BASE_DIR / "models" / "preprocessor.pkl"

try:
    model = joblib.load(MODEL_PATH)
    preprocessor = joblib.load(PREPROCESSOR_PATH)
except Exception as e:
    st.error(f"Error loading model or preprocessor:\n\n{e}")
    st.stop()


# ======================================================
# Single Prediction Page
# ======================================================

def show_single_prediction():

    st.title("🔍 Single Machine Prediction")
    st.caption("Predict whether a machine is Healthy or Unhealthy")

    st.divider()

    left, right = st.columns(2)

    with left:

        deviceType = st.selectbox(
            "Device Type",
            [
                "CNC",
                "LaserCutter",
                "HeavyDutyDrill",
                "SpotWelder",
                "LaserWelder",
                "MetalPress",
                "Furnace",
                "ConveyorBelt",
                "AirWrench",
            ],
        )

        country = st.selectbox(
            "Country",
            [
                "china",
                "germany",
                "japan",
            ],
        )

        city = st.selectbox(
            "City",
            [
                "berlin",
                "osaka",
                "shenzhen",
                "tokyo",
            ],
        )

        area = st.selectbox(
            "Area",
            [
                "adlershof-technology-park",
                "jiaotang",
                "keihanshin-industrial-zone",
                "keiyo-industrial-zone",
            ],
        )

        day_of_week = st.selectbox(
            "Day of Week",
            [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday",
                "Saturday",
                "Sunday",
            ],
        )

    with right:

        temperature = st.number_input(
            "Temperature",
            value=30.0,
            step=0.1,
        )

        hour = st.slider(
            "Hour",
            0,
            23,
            12,
        )

        day = st.slider(
            "Day",
            1,
            31,
            15,
        )

        minutes = st.slider(
            "Minutes",
            0,
            59,
            30,
        )

    st.divider()

    if st.button("🚀 Predict Machine Health", use_container_width=True):

        try:

            input_df = pd.DataFrame(
                {
                    "deviceType": [deviceType],
                    "country": [country],
                    "city": [city],
                    "area": [area],
                    "temperature": [temperature],
                    "hour": [hour],
                    "day": [day],
                    "minutes": [minutes],
                    "day_of_week": [day_of_week],
                }
            )

            transformed = preprocessor.transform(input_df)

            prediction = model.predict(transformed)[0]

            probability = model.predict_proba(transformed)[0].max() * 100

            show_result(prediction, probability)

        except Exception as e:

            st.error("Prediction Failed ❌")

            st.exception(e)