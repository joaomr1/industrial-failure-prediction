# ⚙️ Industrial Failure Prediction (MVP)

> End-to-end predictive maintenance project using industrial sensor data. Includes data cleaning, feature analysis, Random Forest and XGBoost modeling, and an interactive Streamlit app for real-time failure prediction.

---

## 🧠 Project Overview

This project demonstrates a complete **Predictive Maintenance** workflow for industrial equipment, combining data exploration, model training, and a real-time interactive app for prediction.

The goal is to predict **potential machine failures** based on sensor readings, helping reduce unplanned downtime and optimize maintenance strategies.

---

## 🚀 Key Features

- 📊 **EDA & Data Cleaning:** Comprehensive analysis and preprocessing of sensor data  
- 🧮 **Machine Learning Models:** Random Forest and XGBoost classifiers for failure prediction  
- ⚖️ **Class Balancing:** Handling rare failure events with resampling techniques  
- 🧠 **Feature Engineering:** Correlation analysis and feature selection  
- 💻 **Interactive Streamlit App:** Real-time prediction from uploaded CSV sensor data  
- 📈 **Model Evaluation:** Confusion matrix, classification report, and accuracy metrics  
- ☁️ **Deployment Ready:** Streamlit app can be deployed locally or via Hugging Face Spaces  

---

## 🧩 Tech Stack

| Category | Tools |
|-----------|--------|
| **Languages** | Python |
| **Libraries** | Pandas, NumPy, Scikit-learn, XGBoost, Matplotlib, Seaborn |
| **Visualization** | Seaborn, Matplotlib |
| **App Framework** | Streamlit |
| **Environment** | Google Colab, VSCode |
| **Version Control** | Git & GitHub |

---
## 📂 Project Structure

```bash
industrial-failure-prediction/
│
├── app/                     # Streamlit app
│   └── app.py
│
├── data/                    # Datasets (raw and processed)
│   ├── raw/
│   │   └── sensor.csv
│   └── processed/
│       └── clean.csv
│
├── models/                  # Trained models
│   ├── rf_model.pkl
│   └── xgb_model.json
│
├── notebooks/               # EDA and model training notebooks
│   ├── EDA.ipynb
│   └── model_training.ipynb
│
├── requirements.txt         # Dependencies
├── LICENSE
└── README.md

```

## 🔬 Workflow Summary

1. **Data Ingestion:**  
   Loaded industrial sensor data (220k+ samples, 55 features)

2. **EDA & Cleaning:**  
   - Removed duplicates  
   - Handled missing values  
   - Standardized features  
   - Visualized distributions and correlations  

3. **Feature Engineering:**  
   - Sensor correlation heatmaps  
   - Variance and distribution filtering  

4. **Model Training:**  
   - Random Forest & XGBoost  
   - Stratified train/test split (80/20)  
   - Class balancing and hyperparameter tuning  

5. **Evaluation:**  
   - Accuracy, Precision, Recall, F1-score  
   - Confusion Matrix visualization  

6. **App Deployment:**  
   - Streamlit interface for CSV uploads  
   - Real-time model predictions and probability outputs  

---

## 📊 Example Results

### Confusion Matrix (XGBoost)

|      | Predicted 0 | Predicted 1 |
|------|--------------|-------------|
| **Actual 0** | 2173 | 422 |
| **Actual 1** | 710 | 155 |

📈 **Accuracy:** 67.3%  
💡 **Insight:** Although rare failures are challenging to detect, the model captures significant signal patterns for early fault detection.

---

## 🌐 Streamlit App Preview

The Streamlit app allows users to upload CSV files with new sensor readings and receive **predicted failure probabilities** instantly.

**App Interface:**

- 1️⃣ Upload CSV (sensor.csv)
- 2️⃣ View data sample
- 3️⃣ Generate prediction with probabilities
- 4️⃣ Download results

---

## 🧭 How to Run Locally

Clone this repository
- git clone https://github.com/joaomr1/industrial-failure-prediction.git
- cd industrial-failure-prediction

Create virtual environment
- python -m venv .venv
- source .venv/bin/activate  # (Mac/Linux)
- .venv\Scripts\activate     # (Windows)

Install dependencies
- pip install -r requirements.txt

Run the app
- streamlit run app/app.py

---

## ☁️ Deploying to Hugging Face Spaces

Create a new Space on Hugging Face

Set “SDK” to Streamlit

Upload:
- app/app.py
- requirements.txt
- /models/rf_model.pkl

Click Deploy 🚀

---

## 📚 Learnings
- ✅ Data preprocessing and feature correlation are crucial for sensor-based ML
- ✅ Class imbalance impacts recall — handled with stratified sampling
- ✅ Real-time dashboards make ML accessible to non-technical users
- ✅ Streamlit provides an elegant bridge between data science and business usability

---

## 🧑‍💻 Author

João Marcos Rosa

Data Scientist | Machine Learning | Automation & Analytics
- 📍 Based in Brazil
- 🌐 LinkedIn
- 💻 GitHub

