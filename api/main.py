from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

# App
app = FastAPI(title="Airline Churn Prediction API")

# Load trained artifacts
model = joblib.load("models/xgb_churn_model.pkl")
scaler = joblib.load("models/scaler.pkl")
feature_columns = joblib.load("models/feature_columns.pkl")

# Request schema


class Customer(BaseModel):
    data: list[float]

# Health check


@app.get("/")
def home():
    return {"message": "Airline Churn API is running ✈️"}

# Prediction endpoint


@app.post("/predict")
def predict(customer: Customer):

    df = pd.DataFrame([customer.data], columns=feature_columns)
    df_scaled = scaler.transform(df)

    proba = model.predict_proba(df_scaled)[0][1]
    prediction = int(proba > 0.5)

    # Your segmentation insight 🔥
    segment = "At-Risk High Value" if prediction == 1 else "Consistent Travelers"

    return {
        "churn_probability": float(proba),
        "churn_prediction": prediction,
        "customer_segment": segment
    }
