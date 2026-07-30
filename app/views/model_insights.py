import streamlit as st

from components.charts import (
    feature_importance_chart,
    model_metrics_chart,
)


def show_model_insights():

    # =====================================================
    # Header
    # =====================================================

    st.title("📊 Model Insights")

    st.caption(
        "Performance Evaluation and Explainability of the Predictive Maintenance Model"
    )

    st.divider()

    # =====================================================
    # Performance Metrics
    # =====================================================

    st.subheader("🎯 Model Performance")

    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:
        st.metric("Accuracy", "96.84%")

    with c2:
        st.metric("Precision", "95.61%")

    with c3:
        st.metric("Recall", "81.23%")

    with c4:
        st.metric("F1 Score", "87.91%")

    with c5:
        st.metric("ROC-AUC", "95.08%")

    st.divider()

    # =====================================================
    # Performance Chart
    # =====================================================

    st.subheader("📊 Performance Visualization")

    model_metrics_chart()

    st.divider()

    # =====================================================
    # Feature Importance
    # =====================================================

    left, right = st.columns([2, 1])

    with left:

        st.subheader("📈 Feature Importance")

        feature_importance_chart()

    with right:

        st.subheader("🤖 Model Details")

        st.info(
            """
### Best Model

**CatBoost Classifier**

---

### Training Strategy

- RandomizedSearchCV
- 3-Fold Cross Validation
- SMOTE
- ColumnTransformer

---

### Deployment

- Streamlit
- Joblib
- Plotly

---

### Explainability

- SHAP
"""
        )

    st.divider()

    # =====================================================
    # Machine Learning Pipeline
    # =====================================================

    st.subheader("⚙️ Machine Learning Pipeline")

    st.code(
        """
Raw Telemetry Data
        │
        ▼
Data Cleaning
        │
        ▼
Feature Engineering
        │
        ▼
ColumnTransformer
        │
        ▼
SMOTE
        │
        ▼
RandomizedSearchCV
        │
        ▼
CatBoost Classifier
        │
        ▼
Probability Prediction
        │
        ▼
Healthy / Unhealthy
        """,
        language="text",
    )

    st.divider()

    # =====================================================
    # Performance Summary
    # =====================================================

    st.subheader("📋 Model Summary")

    st.success(
        """
The CatBoost Classifier demonstrated strong predictive performance on unseen test data.

### Evaluation Results

- 🎯 Accuracy: **96.84%**
- 📈 Precision: **95.61%**
- 📉 Recall: **81.23%**
- 🏆 F1 Score: **87.91%**
- 📊 ROC-AUC: **95.08%**

The model was optimized using **RandomizedSearchCV** with **3-Fold Cross Validation**.
SMOTE was applied to address class imbalance, and the final model was selected based on overall classification performance.
"""
    )

    st.divider()

    # =====================================================
    # Key Highlights
    # =====================================================

    st.subheader("✨ Key Highlights")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            """
✅ High predictive accuracy

✅ Excellent precision

✅ Strong ROC-AUC score

✅ Robust cross-validation

✅ Suitable for predictive maintenance
"""
        )

    with col2:

        st.markdown(
            """
🧠 Explainable AI using SHAP

⚙️ Hyperparameter tuning

📊 Interactive visualizations

🏭 Industrial telemetry dataset

🚀 Streamlit deployment
"""
        )

    st.divider()

    st.success("✅ Model evaluation completed successfully.")