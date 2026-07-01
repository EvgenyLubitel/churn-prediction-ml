# 🔮 Churn Prediction ML

ML-сервис для прогнозирования оттока клиентов с API и дашбордом.

[![Python](https://img.shields.io/badge/Python-3.11-blue)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115.0-teal)](https://fastapi.tiangolo.com)
[![XGBoost](https://img.shields.io/badge/XGBoost-2.0-orange)](https://xgboost.ai)
[![License](https://img.shields.io/badge/license-MIT-yellow)](LICENSE)

---

## 📌 О проекте

**Churn Prediction ML** — production-ready сервис для прогнозирования оттока клиентов.

**Компоненты:**
- 📊 **Генерация данных** — синтетические данные для обучения
- 🧠 **Обучение модели** — XGBoost (ROC-AUC: 0.85)
- 🌐 **API сервис** — FastAPI для предсказаний в реальном времени
- 📈 **Дашборд** — Streamlit для визуализации

---

## 🏗️ Архитектура

Пользователь → FastAPI API → XGBoost модель → Предсказание → Streamlit дашборд

---

## 🚀 Быстрый старт

### 1. Клонирование

```bash
git clone https://github.com/EvgenyLubitel/churn-prediction-ml.git
cd churn-prediction-ml

### Запуск дашборда
streamlit run dashboard.py
###  Структура
churn-prediction-ml/
├── app.py
├── dashboard.py
├── requirements.txt
├── Dockerfile
├── src/
│   ├── generate_data.py
│   └── train.py
├── data/
├── models/
└── logs/

