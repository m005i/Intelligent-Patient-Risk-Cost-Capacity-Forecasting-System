from app.core.config import settings

DATASET = f"{settings.GOOGLE_CLOUD_PROJECT}.{settings.BIGQUERY_DATASET}"

# Training Queries
TRAIN_DISEASE_RISK_SQL = f"""
CREATE OR REPLACE MODEL `{DATASET}.disease_risk_model`
OPTIONS(model_type='AUTOML_CLASSIFIER', input_label_cols=['risk_label'], budget_hours=1.0) AS
SELECT
    * EXCEPT(patient_id)
FROM
    `{DATASET}.patient_clinical`
WHERE
    risk_label IS NOT NULL
"""

TRAIN_READMISSION_SQL = f"""
CREATE OR REPLACE MODEL `{DATASET}.readmission_model`
OPTIONS(model_type='LOGISTIC_REG', input_label_cols=['readmitted']) AS
SELECT
    * EXCEPT(patient_id, visit_id, admission_date, discharge_date)
FROM
    `{DATASET}.readmission_history`
"""

TRAIN_COST_SQL = f"""
CREATE OR REPLACE MODEL `{DATASET}.cost_model`
OPTIONS(model_type='BOOSTED_TREE_REGRESSOR', input_label_cols=['total_cost']) AS
SELECT
    * EXCEPT(patient_id, visit_id)
FROM
    `{DATASET}.cost_history`
"""

TRAIN_CAPACITY_SQL = f"""
CREATE OR REPLACE MODEL `{DATASET}.capacity_forecast_model`
OPTIONS(model_type='ARIMA_PLUS', time_series_timestamp_col='date', time_series_data_col='occupancy_count') AS
SELECT
    date,
    occupancy_count
FROM
    `{DATASET}.census_history`
"""

# Prediction Queries
PREDICT_DISEASE_RISK_SQL = f"""
SELECT *
FROM ML.PREDICT(MODEL `{DATASET}.disease_risk_model`,
  (SELECT * FROM `{DATASET}.patient_clinical` WHERE patient_id = @patient_id))
"""

PREDICT_READMISSION_SQL = f"""
SELECT *
FROM ML.PREDICT(MODEL `{DATASET}.readmission_model`,
  (SELECT * FROM `{DATASET}.readmission_history` WHERE patient_id = @patient_id))
"""

PREDICT_COST_SQL = f"""
SELECT *
FROM ML.PREDICT(MODEL `{DATASET}.cost_model`,
  (SELECT * FROM `{DATASET}.cost_history` WHERE patient_id = @patient_id))
"""

FORECAST_CAPACITY_SQL = f"""
SELECT *
FROM ML.FORECAST(MODEL `{DATASET}.capacity_forecast_model`,
                 STRUCT(30 AS horizon, 0.8 AS confidence_level))
"""

# Explainability Queries
EXPLAIN_READMISSION_SQL = f"""
SELECT *
FROM ML.EXPLAIN_PREDICT(MODEL `{DATASET}.readmission_model`,
  (SELECT * FROM `{DATASET}.readmission_history`),
  STRUCT(3 AS top_k_features))
LIMIT 10
"""

EXPLAIN_COST_SQL = f"""
SELECT *
FROM ML.EXPLAIN_PREDICT(MODEL `{DATASET}.cost_model`,
  (SELECT * FROM `{DATASET}.cost_history`),
  STRUCT(3 AS top_k_features))
LIMIT 10
"""

# Evaluation Queries
EVALUATE_DISEASE_RISK_SQL = f"""
SELECT *
FROM ML.EVALUATE(MODEL `{DATASET}.disease_risk_model`,
  (SELECT * FROM `{DATASET}.patient_clinical`))
"""

EVALUATE_READMISSION_SQL = f"""
SELECT *
FROM ML.EVALUATE(MODEL `{DATASET}.readmission_model`,
  (SELECT * FROM `{DATASET}.readmission_history`))
"""

EVALUATE_COST_SQL = f"""
SELECT *
FROM ML.EVALUATE(MODEL `{DATASET}.cost_model`,
  (SELECT * FROM `{DATASET}.cost_history`))
"""

EVALUATE_CAPACITY_SQL = f"""
SELECT *
FROM ML.EVALUATE(MODEL `{DATASET}.capacity_forecast_model`,
  (SELECT * FROM `{DATASET}.census_history`))
"""
