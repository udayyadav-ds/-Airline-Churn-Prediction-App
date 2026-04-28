# ✈️ Airline Churn Prediction System

End-to-end Machine Learning system to predict customer churn and segment high-value users.

## 🚀 Features
- XGBoost churn prediction model
- Customer segmentation using K-Means
- FastAPI backend (ML serving)
- Docker containerization
- Streamlit frontend UI

## 🧠 Model Insights
- **Consistent Travelers** → Low risk
- **At-Risk High Value** → High churn risk (priority segment)

## 🏗️ Tech Stack
- Python, Pandas, NumPy
- Scikit-learn, XGBoost
- FastAPI
- Docker
- Streamlit

## ▶️ Run Locally

### 1. Build Docker
```bash
docker build -t airline-churn-api .
docker run -p 8000:8000 airline-churn-api