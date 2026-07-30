# 🏭 Daikibo AI – Smart Factory Predictive Maintenance

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10-blue?style=for-the-badge&logo=python)
![CatBoost](https://img.shields.io/badge/CatBoost-Classifier-yellow?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?style=for-the-badge&logo=streamlit)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?style=for-the-badge&logo=scikitlearn)
![Plotly](https://img.shields.io/badge/Plotly-Dashboard-blueviolet?style=for-the-badge&logo=plotly)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

### AI-Powered Predictive Maintenance Dashboard for Smart Manufacturing

Predict equipment failures before they happen using Machine Learning.

</div>

---

# 📌 Overview

Daikibo AI is an end-to-end Machine Learning application that predicts whether industrial machines are **Healthy** or **Unhealthy** using telemetry data collected from smart factory equipment.

The project demonstrates the complete ML workflow, from preprocessing and feature engineering to model optimization, explainability, and deployment through an interactive Streamlit dashboard.

---

# ✨ Features

## 🤖 Machine Learning

- CatBoost Classifier
- RandomizedSearchCV Hyperparameter Tuning
- 3-Fold Cross Validation
- SMOTE for Class Balancing
- Feature Engineering
- ColumnTransformer Pipeline
- SHAP Explainability

---

## 📊 Interactive Dashboard

- 📌 Project Overview
- 🔍 Single Machine Prediction
- 📂 Batch CSV Prediction
- 📈 Feature Importance
- 📊 Model Insights
- 📉 Performance Metrics
- 🧠 Explainable AI
- 📥 Download Prediction Results

---

# 📈 Model Performance

| Metric | Score |
|---------|-------|
| Accuracy | **96.84%** |
| Precision | **95.61%** |
| Recall | **81.23%** |
| F1 Score | **87.91%** |
| ROC-AUC | **95.08%** |

The CatBoost model achieved high predictive performance while maintaining a strong balance between precision and recall, making it suitable for predictive maintenance applications.

---

# 🏭 Machine Learning Pipeline

```text
Raw Telemetry Data
        │
        ▼
Data Cleaning
        │
        ▼
Exploratory Data Analysis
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
Model Evaluation
        │
        ▼
SHAP Explainability
        │
        ▼
Streamlit Deployment
```

---

# 📂 Dataset Features

| Feature | Description |
|----------|-------------|
| Device Type | Industrial machine type |
| Country | Factory country |
| City | Factory city |
| Area | Manufacturing zone |
| Temperature | Machine temperature |
| Hour | Hour of operation |
| Day | Day of month |
| Minutes | Minute of operation |
| Day of Week | Operational weekday |

Target Variable

```
Healthy
Unhealthy
```

---

# 🛠️ Tech Stack

### Programming

- Python

### Machine Learning

- Scikit-Learn
- CatBoost
- SHAP
- imbalanced-learn

### Data Processing

- NumPy
- Pandas

### Visualization

- Plotly
- Matplotlib

### Deployment

- Streamlit

---

# 📁 Project Structure

```text
Daikibo-AI/
│
├── app/
│   ├── components/
│   ├── views/
│   ├── assets/
│   ├── app.py
│   └── requirements.txt
│
├── models/
│   ├── catboost_model.pkl
│   └── preprocessor.pkl
│
├── notebooks/
│
├── data/
│
├── README.md
│
└── LICENSE
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Daikibo-AI.git
```

Go to the project

```bash
cd Daikibo-AI
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run Streamlit

```bash
streamlit run app.py
```

---

# 📸 Dashboard Preview

> Add screenshots here.

Example

```
assets/dashboard.png

assets/prediction.png

assets/model_insights.png
```

---

# 📊 Future Improvements

- Live IoT Sensor Integration
- Real-Time Monitoring Dashboard
- Cloud Deployment
- REST API
- Model Monitoring
- Drift Detection
- Automated Retraining
- Alert Notification System

---

# 🎯 Learning Outcomes

This project demonstrates practical experience with:

- Data Cleaning
- Exploratory Data Analysis
- Feature Engineering
- Machine Learning Pipelines
- Hyperparameter Optimization
- Cross Validation
- Model Explainability
- Dashboard Development
- Model Deployment

---

# 👨‍💻 Author

**Jenil**

Computer Science Engineering Student

Machine Learning • Data Analytics • AI

GitHub:
https://github.com/yourusername

LinkedIn:
https://linkedin.com/in/yourprofile

---

# ⭐ If you found this project useful

Please consider giving this repository a ⭐ on GitHub.

---

# 📄 License

This project is licensed under the MIT License.