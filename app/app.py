
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(page_title="Industrial Failure Prediction", page_icon="🛠️", layout="centered")
st.title("🛠️ Industrial Failure Prediction (MVP)")

st.markdown("""
Upload a row of sensor readings to predict failure (0/1).  
Train a model first using the notebooks, which will save `models/model.pkl`.
""")

model_path = Path("models/model.pkl")
if not model_path.exists():
    st.warning("Model not found at `models/model.pkl`. Please train and save the model first.")
else:
    model = joblib.load(model_path)

uploaded = st.file_uploader("Upload a CSV with a single row of sensor data", type=["csv"])
if uploaded and model_path.exists():
    df = pd.read_csv(uploaded)
    st.write("Preview:", df.head())
    try:
        pred = model.predict(df.values)
        st.success(f"Prediction: {int(pred[0])} (1 = failure, 0 = normal)")
    except Exception as e:
        st.error(f"Could not predict. Error: {e}")
