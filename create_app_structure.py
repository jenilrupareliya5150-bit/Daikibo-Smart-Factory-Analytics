import os

folders = [
    "app",
    "app/assets",
    "app/pages",
    "app/components",
    "app/utils",
    "app/temp",
]

files = [
    "app/app.py",
    "app/utils.py",
    "app/requirements.txt",
    "app/pages/1_🏠_Dashboard.py",
    "app/pages/2_🔍_Single_Prediction.py",
    "app/pages/3_📂_Batch_Prediction.py",
    "app/pages/4_📊_Model_Insights.py",
    "app/pages/5_ℹ️_About.py",
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

for file in files:
    if not os.path.exists(file):
        with open(file, "w", encoding="utf-8") as f:
            pass

print("=" * 50)
print("✅ Streamlit App Structure Created Successfully")
print("=" * 50)