import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import (classification_report, confusion_matrix,
                             roc_auc_score, roc_curve)
from xgboost import XGBClassifier
from imblearn.over_sampling import SMOTE
import os

os.makedirs('../output', exist_ok=True)

# ── 1. LOAD & MERGE ──────────────────────────────────────────
features = pd.read_csv('../data/raw/ecommerce_customer_features.csv')
targets  = pd.read_csv('../data/raw/ecommerce_customer_targets.csv')
df = pd.merge(features, targets, on='Customer_ID')

# ── 2. PREPROCESSING ─────────────────────────────────────────
# Encode kolom kategorikal
le = LabelEncoder()
df['loyalty_member'] = le.fit_transform(df['loyalty_member'])   # No=0, Yes=1
df['churn_flag']     = le.fit_transform(df['churned'])          # No=0, Yes=1

# Pisahkan fitur dan label
drop_cols = ['Customer_ID', 'churned', 'churn_flag']
X = df.drop(columns=drop_cols)
y = df['churn_flag']

# ── 3. SPLIT DATA ─────────────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print(f"Train: {X_train.shape}, Test: {X_test.shape}")

# ── 4. SMOTE — tangani imbalanced data ───────────────────────
smote = SMOTE(random_state=42)
X_train_sm, y_train_sm = smote.fit_resample(X_train, y_train)
print(f"Setelah SMOTE — Train: {X_train_sm.shape}")
print(f"Distribusi: {pd.Series(y_train_sm).value_counts().to_dict()}")

# ── 5. TRAIN MODEL ────────────────────────────────────────────
model = XGBClassifier(
    n_estimators=200,
    max_depth=5,
    learning_rate=0.1,
    use_label_encoder=False,
    eval_metric='logloss',
    random_state=42
)
model.fit(X_train_sm, y_train_sm)

# ── 6. EVALUASI ───────────────────────────────────────────────
y_pred      = model.predict(X_test)
y_pred_prob = model.predict_proba(X_test)[:, 1]

print("\n── Classification Report ──")
print(classification_report(y_test, y_pred, target_names=['No Churn', 'Churn']))
print(f"ROC-AUC Score: {roc_auc_score(y_test, y_pred_prob):.4f}")

# ── 7. PLOT CONFUSION MATRIX ──────────────────────────────────
plt.figure(figsize=(5, 4))
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
            xticklabels=['No Churn', 'Churn'],
            yticklabels=['No Churn', 'Churn'])
plt.title('Confusion Matrix')
plt.ylabel('Actual')
plt.xlabel('Predicted')
plt.tight_layout()
plt.savefig('../output/5_confusion_matrix.png')
plt.show()

# ── 8. PLOT ROC CURVE ─────────────────────────────────────────
fpr, tpr, _ = roc_curve(y_test, y_pred_prob)
auc_score   = roc_auc_score(y_test, y_pred_prob)

plt.figure(figsize=(6, 4))
plt.plot(fpr, tpr, color='tomato', label=f'AUC = {auc_score:.4f}')
plt.plot([0, 1], [0, 1], 'k--')
plt.title('ROC Curve')
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.legend()
plt.tight_layout()
plt.savefig('../output/6_roc_curve.png')
plt.show()

# ── 9. PLOT FEATURE IMPORTANCE ────────────────────────────────
plt.figure(figsize=(8, 5))
importance = pd.Series(model.feature_importances_, index=X.columns)
importance.sort_values().plot(kind='barh',
    color=['tomato' if v > importance.mean() else 'steelblue'
           for v in importance.sort_values()])
plt.title('Feature Importance')
plt.axvline(importance.mean(), color='black', linestyle='--', linewidth=0.8)
plt.tight_layout()
plt.savefig('../output/7_feature_importance.png')
plt.show()

# ── 10. SIMPAN HASIL PREDIKSI ─────────────────────────────────
result = X_test.copy()
result['actual_churn']      = y_test.values
result['predicted_churn']   = y_pred
result['churn_probability']  = y_pred_prob.round(4)

# Tambah risk label
def risk_label(prob):
    if prob >= 0.7:   return 'High Risk'
    elif prob >= 0.4: return 'Medium Risk'
    else:             return 'Low Risk'

result['risk_level'] = result['churn_probability'].apply(risk_label)
result.to_csv('../data/processed/churn_predictions.csv', index=False)
print("\nHasil prediksi tersimpan di data/processed/churn_predictions.csv")
print(result['risk_level'].value_counts())