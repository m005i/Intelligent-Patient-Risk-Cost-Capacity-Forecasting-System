from fastapi import APIRouter, HTTPException
from app.services.bigquery_service import bq_service
from app.core import queries

router = APIRouter()

def execute_simple_query(query: str):
    client = bq_service.get_client()
    query_job = client.query(query)
    return [dict(row) for row in query_job.result()]

@router.get("/disease-risk")
def evaluate_disease_risk():
    return execute_simple_query(queries.EVALUATE_DISEASE_RISK_SQL)

@router.get("/readmission")
def evaluate_readmission():
    return execute_simple_query(queries.EVALUATE_READMISSION_SQL)

@router.get("/cost")
def evaluate_cost():
    return execute_simple_query(queries.EVALUATE_COST_SQL)

@router.get("/capacity")
def evaluate_capacity():
    return execute_simple_query(queries.EVALUATE_CAPACITY_SQL)
