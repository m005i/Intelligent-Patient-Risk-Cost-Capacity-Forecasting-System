from fastapi import APIRouter, HTTPException, Query
from typing import Any, List
from google.cloud import bigquery
from app.services.bigquery_service import bq_service
from app.core import queries

router = APIRouter()

def execute_query(query: str, params: list):
    client = bq_service.get_client()
    job_config = bigquery.QueryJobConfig(query_parameters=params)
    query_job = client.query(query, job_config=job_config)
    return [dict(row) for row in query_job.result()]

@router.get("/disease-risk/{patient_id}")
def predict_disease_risk(patient_id: str):
    """
    Get disease risk prediction for a patient.
    """
    params = [bigquery.ScalarQueryParameter("patient_id", "STRING", patient_id)]
    results = execute_query(queries.PREDICT_DISEASE_RISK_SQL, params)
    if not results:
        raise HTTPException(status_code=404, detail="Patient found found in clinical data")
    return results[0]

@router.get("/readmission/{patient_id}")
def predict_readmission(patient_id: str):
    """
    Get readmission probability for a patient.
    """
    params = [bigquery.ScalarQueryParameter("patient_id", "STRING", patient_id)]
    results = execute_query(queries.PREDICT_READMISSION_SQL, params)
    if not results:
        raise HTTPException(status_code=404, detail="Patient data not found")
    return results[0]

@router.get("/cost/{patient_id}")
def predict_cost(patient_id: str):
    """
    Get predicted treatment cost for a patient.
    """
    params = [bigquery.ScalarQueryParameter("patient_id", "STRING", patient_id)]
    results = execute_query(queries.PREDICT_COST_SQL, params)
    if not results:
        raise HTTPException(status_code=404, detail="Patient data not found")
    return results[0]

@router.post("/batch/{model_name}")
def predict_batch(model_name: str, table_name: str):
    """
    Trigger batch prediction saving results to a table.
    """
    # Simplified implementation: Just trigger a query to save results
    # Real implementation would allow specifying source/dest tables safely
    return {"status": "not_implemented_in_poc", "message": "Batch prediction would trigger INSERT INTO ... SELECT FROM ML.PREDICT"}

# Forecasting Endpoint
forecast_router = APIRouter()

@forecast_router.get("/capacity")
def forecast_capacity(horizon: int = 30):
    """
    Get bed capacity forecast for the next 30 days (default).
    """
    # Note: horizon is hardcoded in query template for POC safety, 
    # but could be injected dynamically if needed.
    # Using the standard query template:
    client = bq_service.get_client()
    query_job = client.query(queries.FORECAST_CAPACITY_SQL)
    results = [dict(row) for row in query_job.result()]
    
    # Format dates
    for row in results:
        if 'forecast_timestamp' in row:
             row['forecast_timestamp'] = row['forecast_timestamp'].isoformat()
             
    return {"horizon": horizon, "predictions": results}
