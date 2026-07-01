from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import numpy as np
import os

print("🚀 Запуск сервера...")

# Проверка наличия модели
if not os.path.exists('models/churn_model.pkl'):
    print("❌ Модель не найдена! Сначала запусти python src/train.py")
    exit(1)

print("📂 Загрузка модели...")
model = joblib.load('models/churn_model.pkl')
scaler = joblib.load('models/scaler.pkl')
print("✅ Модель загружена")

app = FastAPI(title="Churn Prediction API")

class CustomerData(BaseModel):
    tenure: float
    monthly_charges: float
    total_charges: float
    contract_type: float
    paperless_billing: float
    payment_method: float
    num_services: float
    avg_monthly_usage: float
    support_tickets: float
    satisfaction_score: float
    age: float
    income: float

@app.get("/")
def root():
    return {"message": "Churn Prediction API", "status": "running"}

@app.post("/predict")
def predict(data: CustomerData):
    try:
        features = np.array([[
            data.tenure, data.monthly_charges, data.total_charges,
            data.contract_type, data.paperless_billing, data.payment_method,
            data.num_services, data.avg_monthly_usage, data.support_tickets,
            data.satisfaction_score, data.age, data.income
        ]])
        features_scaled = scaler.transform(features)
        prediction = model.predict(features_scaled)[0]
        probability = model.predict_proba(features_scaled)[0][1]

        return {
            "churn_prediction": int(prediction),
            "churn_probability": round(float(probability), 4),
            "risk": "high" if probability > 0.5 else "low"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    print("🌐 Запуск Uvicorn на http://0.0.0.0:8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)