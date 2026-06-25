# Customer Churn Prediction & Cohort Analysis
End-to-end Data Analytics Portfolio Project

## Overview
Project ini bertujuan menganalisis perilaku pelanggan e-commerce,
memprediksi pelanggan yang berpotensi churn, dan memvisualisasikan
insight bisnis melalui dashboard interaktif Power BI.

## Business Questions
- Siapa pelanggan yang berpotensi berhenti berbelanja?
- Cohort pelanggan mana yang memiliki churn rate tertinggi?
- Faktor apa yang paling mempengaruhi keputusan pelanggan untuk churn?

## Tech Stack
- Python (PyCharm) — EDA, Feature Engineering, Machine Learning
- Pandas, Numpy — Data manipulation
- Scikit-learn, XGBoost — Churn prediction model
- SMOTE — Handle imbalanced data
- SQLite + SQL — Cohort analysis query
- Power BI — Interactive dashboard

## Key Results
- Model Accuracy: 96% dengan XGBoost + SMOTE
- ROC-AUC Score: 0.9921
- Churn Rate: 15.5% dari 6.000 pelanggan
- Insight utama: days_since_last_purchase adalah faktor terkuat penyebab churn

## Key Insights
1. Pelanggan yang tidak belanja lebih dari 60 hari berisiko churn tinggi
2. Cohort pelanggan baru 0-9 bulan memiliki churn rate tertinggi 17.62%
3. Pelanggan lama 50+ bulan lebih loyal dengan churn rate 13.50%
4. Engagement score rendah dan lama tidak aktif adalah sinyal kuat churn

## Dashboard Power BI
3 halaman dashboard:
1. KPI Overview — Total customers, churn rate, avg order value
2. Churn Prediction — Risk level distribution, prediksi per pelanggan
3. Cohort Analysis — Churn rate per kelompok usia akun

## Author
Tania Damayanti - linkedin.com/in/taniadamayanti - damayantitania.mutu@gmail.com
