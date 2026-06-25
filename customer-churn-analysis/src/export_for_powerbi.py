import pandas as pd
import sqlite3
import os

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
export_dir = os.path.join(base, 'data', 'processed')
os.makedirs(export_dir, exist_ok=True)

# ── 1. Load & merge data ──────────────────────────────────────
features = pd.read_csv(os.path.join(base, 'data/raw/ecommerce_customer_features.csv'))
targets  = pd.read_csv(os.path.join(base, 'data/raw/ecommerce_customer_targets.csv'))
df = pd.merge(features, targets, on='Customer_ID')

# ── 2. Export 1: Data utama lengkap ──────────────────────────
df.to_csv(os.path.join(export_dir, 'pb1_main_data.csv'), index=False)
print("✅ pb1_main_data.csv")

# ── 3. Export 2: Hasil prediksi churn ────────────────────────
pred = pd.read_csv(os.path.join(export_dir, 'churn_predictions.csv'))
pred.to_csv(os.path.join(export_dir, 'pb2_churn_predictions.csv'), index=False)
print("✅ pb2_churn_predictions.csv")

# ── 4. Export 3: Cohort result ────────────────────────────────
cohort = pd.read_csv(os.path.join(export_dir, 'cohort_result.csv'))
cohort.to_csv(os.path.join(export_dir, 'pb3_cohort_analysis.csv'), index=False)
print("✅ pb3_cohort_analysis.csv")

# ── 5. Export 4: Summary KPI ─────────────────────────────────
total        = len(df)
total_churn  = (df['churned'] == 'Yes').sum()
churn_rate   = round(total_churn / total * 100, 2)
avg_order    = round(df['avg_order_value'].mean(), 2)
avg_eng      = round(df['engagement_score'].mean(), 2)
avg_sat      = round(df['satisfaction_score'].mean(), 2)

kpi = pd.DataFrame([{
    'total_customers'   : total,
    'total_churn'       : total_churn,
    'churn_rate_pct'    : churn_rate,
    'avg_order_value'   : avg_order,
    'avg_engagement'    : avg_eng,
    'avg_satisfaction'  : avg_sat
}])
kpi.to_csv(os.path.join(export_dir, 'pb4_kpi_summary.csv'), index=False)
print("✅ pb4_kpi_summary.csv")

# ── 6. Export 5: Churn by risk level ─────────────────────────
risk_summary = pred['risk_level'].value_counts().reset_index()
risk_summary.columns = ['risk_level', 'count']
risk_summary.to_csv(os.path.join(export_dir, 'pb5_risk_summary.csv'), index=False)
print("✅ pb5_risk_summary.csv")

print(f"\nSemua file tersimpan di: {export_dir}")