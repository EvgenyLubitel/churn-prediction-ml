import streamlit as st
import pandas as pd
import requests
import json

st.set_page_config(page_title="Churn Dashboard", layout="wide")

st.title("📊 Churn Prediction Dashboard")

# Ввод данных
st.sidebar.header("Введите данные клиента")

tenure = st.sidebar.slider("Tenure (мес)", 0, 60, 12)
monthly_charges = st.sidebar.slider("Monthly Charges", 0, 200, 45)
total_charges = st.sidebar.slider("Total Charges", 0, 5000, 540)
support_tickets = st.sidebar.slider("Support Tickets", 0, 10, 1)
satisfaction_score = st.sidebar.slider("Satisfaction Score", 1, 5, 4)

if st.sidebar.button("🔮 Предсказать отток"):
    data = {
        "tenure": tenure,
        "monthly_charges": monthly_charges,
        "total_charges": total_charges,
        "contract_type": 1.0,
        "paperless_billing": 1.0,
        "payment_method": 2.0,
        "num_services": 3.0,
        "avg_monthly_usage": 120.0,
        "support_tickets": support_tickets,
        "satisfaction_score": satisfaction_score,
        "age": 35.0,
        "income": 50000.0
    }

    try:
        response = requests.post(
            "http://localhost:8000/predict",
            json=data,
            headers={"Content-Type": "application/json"}
        )
        result = response.json()

        col1, col2, col3 = st.columns(3)
        col1.metric("Churn Prediction", "✅ Нет" if result['churn_prediction'] == 0 else "⚠️ Да")
        col2.metric("Вероятность", f"{result['churn_probability']:.2%}")
        col3.metric("Риск", result['risk'].upper())

        st.progress(result['churn_probability'])

    except Exception as e:
        st.error(f"Ошибка: {e}")