import pandas as pd
import sqlite3
import os

os.makedirs('../data/processed', exist_ok=True)
os.makedirs('../output', exist_ok=True)

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ── 1. Load & merge data ──────────────────────────────────────
features = pd.read_csv(os.path.join(base, 'data/raw/ecommerce_customer_features.csv'))
targets  = pd.read_csv(os.path.join(base, 'data/raw/ecommerce_customer_targets.csv'))
df = pd.merge(features, targets, on='Customer_ID')

# ── 2. Masukkan ke SQLite ─────────────────────────────────────
conn = sqlite3.connect(':memory:')
df.to_sql('customers', conn, index=False, if_exists='replace')
print("Database SQLite siap. Total rows:", pd.read_sql("SELECT COUNT(*) as total FROM customers", conn).iloc[0,0])

# ── 3. Jalankan query SQL dari file ───────────────────────────
with open(os.path.join(base, 'sql', 'cohort_analysis.sql'), 'r') as f:
    sql = f.read()

result = pd.read_sql(sql, conn)

# ── 4. Tampilkan & simpan hasil ───────────────────────────────
print("\n── Cohort Analysis Result ──")
print(result.to_string(index=False))

result.to_csv(os.path.join(base, 'data/processed/cohort_result.csv'), index=False)
print("\nHasil tersimpan di data/processed/cohort_result.csv")

conn.close()