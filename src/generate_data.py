import pandas as pd
import numpy as np
from sklearn.datasets import make_classification
import os

os.makedirs('data/raw', exist_ok=True)

X, y = make_classification(
    n_samples=5000,
    n_features=12,
    n_informative=8,
    n_redundant=2,
    n_clusters_per_class=1,
    random_state=42
)

columns = [
    'tenure', 'monthly_charges', 'total_charges', 'contract_type',
    'paperless_billing', 'payment_method', 'num_services',
    'avg_monthly_usage', 'support_tickets', 'satisfaction_score',
    'age', 'income'
]
df = pd.DataFrame(X, columns=columns)
df['churn'] = y

df.to_csv('data/raw/customer_data.csv', index=False)
print(f"✅ Сгенерировано {len(df)} записей")
print(df.head())