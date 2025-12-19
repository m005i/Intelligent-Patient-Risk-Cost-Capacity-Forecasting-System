from fastapi import APIRouter, HTTPException, BackgroundTasks
from app.services.bigquery_service import bq_service
from app.core import queries

router = APIRouter()

def run_training_job(query: str):
    client = bq_service.get_client()
    try:
        query_job = client.query(query)
        # We don't wait for result here in background task usually, but query() just starts it.
        # Ideally we might want to check status later or log job ID.
        print(f"Started training job: {query_job.job_id}")
    except Exception as e:
        print(f"Training job failed: {e}")

@router.post("/disease-risk")
def train_disease_risk(background_tasks: BackgroundTasks):
    """
    Trigger training for the Disease Risk (AutoML) model.
    """
    background_tasks.add_task(run_training_job, queries.TRAIN_DISEASE_RISK_SQL)
    return {"status": "training_initiated", "model": "disease_risk_model"}

@router.post("/readmission")
def train_readmission(background_tasks: BackgroundTasks):
    """
    Trigger training for the Readmission (Logistic Regression) model.
    """
    background_tasks.add_task(run_training_job, queries.TRAIN_READMISSION_SQL)
    return {"status": "training_initiated", "model": "readmission_model"}

@router.post("/cost")
def train_cost(background_tasks: BackgroundTasks):
    """
    Trigger training for the Cost (Boosted Tree) model.
    """
    background_tasks.add_task(run_training_job, queries.TRAIN_COST_SQL)
    return {"status": "training_initiated", "model": "cost_model"}

@router.post("/capacity")
def train_capacity(background_tasks: BackgroundTasks):
    """
    Trigger training for the Capacity Forecast (ARIMA+) model.
    """
    background_tasks.add_task(run_training_job, queries.TRAIN_CAPACITY_SQL)
    return {"status": "training_initiated", "model": "capacity_forecast_model"}
