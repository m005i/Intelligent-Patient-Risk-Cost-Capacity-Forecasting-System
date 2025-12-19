from fastapi import APIRouter, HTTPException, BackgroundTasks
from typing import List
from app.models.schemas import PatientClinicalData, ReadmissionData, CostData, CensusData
from app.services.bigquery_service import bq_service

router = APIRouter()

def insert_rows_stream(table_id: str, rows: List[dict]):
    client = bq_service.get_client()
    errors = client.insert_rows_json(table_id, rows)
    if errors:
        print(f"Encountered errors while inserting rows: {errors}")
        # robust logging needed here

@router.post("/patient-clinical", status_code=202)
def upload_patient_clinical(data: List[PatientClinicalData], background_tasks: BackgroundTasks):
    """
    Upload clinical data for disease risk analysis.
    """
    rows = [item.dict() for item in data]
    # In a real scenario, table IDs should be from config
    table_id = f"{bq_service.dataset_id}.patient_clinical" 
    background_tasks.add_task(insert_rows_stream, table_id, rows)
    return {"status": "processing", "items_count": len(rows)}

@router.post("/readmission", status_code=202)
def upload_readmission(data: List[ReadmissionData], background_tasks: BackgroundTasks):
    """
    Upload historical data for readmission training.
    """
    rows = [item.dict() for item in data]
    table_id = f"{bq_service.dataset_id}.readmission_history"
    background_tasks.add_task(insert_rows_stream, table_id, rows)
    return {"status": "processing", "items_count": len(rows)}

@router.post("/cost", status_code=202)
def upload_cost(data: List[CostData], background_tasks: BackgroundTasks):
    """
    Upload financial data for cost modeling.
    """
    rows = [item.dict() for item in data]
    table_id = f"{bq_service.dataset_id}.cost_history"
    background_tasks.add_task(insert_rows_stream, table_id, rows)
    return {"status": "processing", "items_count": len(rows)}

@router.post("/census", status_code=202)
def upload_census(data: List[CensusData], background_tasks: BackgroundTasks):
    """
    Upload historical census data for forecasting.
    """
    rows = [item.dict() for item in data]
    table_id = f"{bq_service.dataset_id}.census_history"
    background_tasks.add_task(insert_rows_stream, table_id, rows)
    return {"status": "processing", "items_count": len(rows)}
