from fastapi import APIRouter, HTTPException
from app.services.bigquery_service import bq_service
from app.core import queries

router = APIRouter()

def execute_simple_query(query: str):
    client = bq_service.get_client()
    query_job = client.query(query)
    return [dict(row) for row in query_job.result()]

@router.get("/readmission")
def explain_readmission():
    """
    Explain readmission predictions (global explanations or sample).
    """
    try:
        results = execute_simple_query(queries.EXPLAIN_READMISSION_SQL)
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Explainability query failed: {e}")

@router.get("/cost")
def explain_cost():
    """
    Explain cost predictions.
    """
    try:
        results = execute_simple_query(queries.EXPLAIN_COST_SQL)
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Explainability query failed: {e}")
