import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load & merge
features = pd.read_csv('../data/raw/ecommerce_customer_features.csv')
targets = pd.read_csv('../data/raw/ecommerce_customer_targets.csv')
df = pd.merge(features, targets, on='Customer_ID')

# Konversi churn ke angka untuk korelasi
df['churn_flag'] = (df['churned'] == 'Yes').astype(int)

os.makedirs('../output', exist_ok=True)

# --- Plot 1: Distribusi Churn ---
plt.figure(figsize=(5, 4))
df['churned'].value_counts().plot(kind='bar', color=['steelblue', 'tomato'])
plt.title('Distribusi Churn')
plt.xlabel('Churn')
plt.ylabel('Jumlah Pelanggan')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('../output/1_churn_distribution.png')
plt.show()

# --- Plot 2: Days Since Last Purchase vs Churn ---
plt.figure(figsize=(7, 4))
sns.boxplot(data=df, x='churned', y='days_since_last_purchase', palette=['steelblue', 'tomato'])
plt.title('Hari Sejak Pembelian Terakhir vs Churn')
plt.tight_layout()
plt.savefig('../output/2_days_since_purchase.png')
plt.show()

# --- Plot 3: Satisfaction Score vs Churn ---
plt.figure(figsize=(7, 4))
sns.boxplot(data=df, x='churned', y='satisfaction_score', palette=['steelblue', 'tomato'])
plt.title('Satisfaction Score vs Churn')
plt.tight_layout()
plt.savefig('../output/3_satisfaction_score.png')
plt.show()

# --- Plot 4: Korelasi fitur dengan Churn ---
plt.figure(figsize=(9, 5))
numeric_cols = df.select_dtypes(include='number').columns.tolist()
corr = df[numeric_cols].corr()['churn_flag'].drop('churn_flag').sort_values()
corr.plot(kind='barh', color=['tomato' if v > 0 else 'steelblue' for v in corr])
plt.title('Korelasi Fitur terhadap Churn')
plt.axvline(0, color='black', linewidth=0.8)
plt.tight_layout()
plt.savefig('../output/4_correlation_churn.png')
plt.show()

print("EDA selesai! Semua grafik tersimpan di folder output/")