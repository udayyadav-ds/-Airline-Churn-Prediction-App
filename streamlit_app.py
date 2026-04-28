import streamlit as st
import requests
import numpy as np
import joblib

st.set_page_config(page_title="Airline Churn Predictor", layout="centered")

st.title("✈️ Airline Churn Prediction App")
st.write("Enter customer features to predict churn risk")

# Load feature columns (same as API)
feature_columns = joblib.load("models/feature_columns.pkl")

# Create inputs dynamically
inputs = []
for col in feature_columns:
    val = st.number_input(f"{col}", value=0.0)
    inputs.append(val)

# Predict button
if st.button("Predict"):
    try:
        response = requests.post(
            "http://localhost:8000/predict",
            json={"data": inputs}
        )

        result = response.json()

        st.subheader("🔮 Prediction Result")

        st.write(f"Churn Probability: {result['churn_probability']:.2f}")
        st.write(f"Prediction: {result['churn_prediction']}")
        st.write(f"Segment: {result['customer_segment']}")

        if result["churn_prediction"] == 1:
            st.error("⚠️ High Risk Customer!")
        else:
            st.success("✅ Low Risk Customer")

    except Exception as e:
        st.error(f"Error: {e}")
