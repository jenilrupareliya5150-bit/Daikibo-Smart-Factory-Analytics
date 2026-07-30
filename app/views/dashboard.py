import streamlit as st

from components.cards import metric_card


def show_dashboard():

    st.title("🏭 Smart Factory Predictive Maintenance")

    st.caption(
        "AI-powered predictive maintenance using Machine Learning."
    )

    st.divider()

    # ===========================
    # KPI Cards
    # ===========================

    col1, col2, col3 = st.columns(3)

    with col1:
        metric_card(
            "Accuracy",
            "96.84%",
            "🎯",
            "Final Test Accuracy",
        )

    with col2:
        metric_card(
            "Best Model",
            "CatBoost",
            "🤖",
            "RandomizedSearchCV",
        )

    with col3:
        metric_card(
            "ROC-AUC",
            "95.08%",
            "📊",
            "Excellent Classification",
        )

    st.divider()

    left, right = st.columns([2, 1])

    with left:

        st.subheader("📌 Project Overview")

        st.write(
            """
This application predicts whether industrial equipment is **Healthy** or **Unhealthy**
using telemetry data collected from a smart manufacturing environment.

The model enables predictive maintenance by identifying machines that are
likely to require attention before a failure occurs.
"""
        )

        st.subheader("✨ Key Features")

        st.markdown("""
- 🔍 Single Machine Prediction
- 📂 Batch CSV Prediction
- 📈 Feature Importance
- 📊 Model Performance Dashboard
- 🧠 SHAP Explainability
""")

    with right:

        st.subheader("🤖 Model Information")

        st.info("""
**Algorithm**

CatBoost Classifier

**Validation**

3-Fold Cross Validation

**Hyperparameter Tuning**

RandomizedSearchCV

**Class Balancing**

SMOTE

**Deployment**

Streamlit
""")

    st.divider()

    st.subheader("📊 Model Performance")

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("Accuracy", "96.84%")
    c2.metric("Precision", "95.61%")
    c3.metric("Recall", "81.23%")
    c4.metric("F1 Score", "87.91%")
    c5.metric("ROC-AUC", "95.08%")

    st.divider()

    st.success(
        """
### ✅ Model Summary

The CatBoost Classifier achieved excellent predictive performance on the
industrial telemetry dataset.

• Accuracy: **96.84%**

• Precision: **95.61%**

• Recall: **81.23%**

• F1 Score: **87.91%**

• ROC-AUC: **95.08%**

The model was trained using **RandomizedSearchCV**, **3-Fold Cross Validation**,
and **SMOTE** for class balancing.
"""
    )