import pandas as pd

# Load data
features = pd.read_csv('../data/raw/ecommerce_customer_features.csv')
targets = pd.read_csv('../data/raw/ecommerce_customer_targets.csv')

# Gabungkan dua file berdasarkan Customer_ID
df = pd.merge(features, targets, on='Customer_ID')

# Cek hasil
print("Shape:", df.shape)
print("\nKolom:", list(df.columns))
print("\n5 baris pertama:")
print(df.head())
print("\nInfo data:")
print(df.info())
print("\nDistribusi Churn:")
print(df['churned'].value_counts())