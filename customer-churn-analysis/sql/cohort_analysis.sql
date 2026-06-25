WITH cohort_base AS (
    SELECT
        Customer_ID,
        account_age_months,
        days_since_last_purchase,
        engagement_score,
        satisfaction_score,
        churned,
        CASE
            WHEN account_age_months BETWEEN 0  AND 9  THEN '0-9 months'
            WHEN account_age_months BETWEEN 10 AND 19 THEN '10-19 months'
            WHEN account_age_months BETWEEN 20 AND 29 THEN '20-29 months'
            WHEN account_age_months BETWEEN 30 AND 39 THEN '30-39 months'
            WHEN account_age_months BETWEEN 40 AND 49 THEN '40-49 months'
            ELSE '50+ months'
        END AS cohort_group
    FROM customers
),
cohort_summary AS (
    SELECT
        cohort_group,
        COUNT(Customer_ID) AS total_customers,
        SUM(CASE WHEN churned = 'Yes' THEN 1 ELSE 0 END) AS total_churn,
        ROUND(SUM(CASE WHEN churned = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(Customer_ID), 2) AS churn_rate_pct,
        ROUND(AVG(days_since_last_purchase), 1) AS avg_days_inactive,
        ROUND(AVG(engagement_score), 2) AS avg_engagement,
        ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction
    FROM cohort_base
    GROUP BY cohort_group
),
risk_segment AS (
    SELECT
        Customer_ID,
        cohort_group,
        churned,
        days_since_last_purchase,
        engagement_score,
        CASE
            WHEN churned = 'Yes' THEN 'Churned'
            WHEN days_since_last_purchase > 60 AND engagement_score < 4 THEN 'High Risk'
            WHEN days_since_last_purchase BETWEEN 30 AND 60 THEN 'Medium Risk'
            ELSE 'Healthy'
        END AS segment
    FROM cohort_base
)
SELECT
    cs.cohort_group,
    cs.total_customers,
    cs.total_churn,
    cs.churn_rate_pct,
    cs.avg_days_inactive,
    cs.avg_engagement,
    cs.avg_satisfaction,
    SUM(CASE WHEN rs.segment = 'High Risk' THEN 1 ELSE 0 END) AS high_risk_count,
    SUM(CASE WHEN rs.segment = 'Medium Risk' THEN 1 ELSE 0 END) AS medium_risk_count,
    SUM(CASE WHEN rs.segment = 'Healthy' THEN 1 ELSE 0 END) AS healthy_count
FROM cohort_summary cs
JOIN risk_segment rs ON cs.cohort_group = rs.cohort_group
GROUP BY cs.cohort_group, cs.total_customers, cs.total_churn, cs.churn_rate_pct,
         cs.avg_days_inactive, cs.avg_engagement, cs.avg_satisfaction
ORDER BY cs.cohort_group;