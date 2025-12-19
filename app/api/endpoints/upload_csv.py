from fastapi import APIRouter, File, UploadFile, HTTPException, BackgroundTasks
from app.services.bigquery_service import bq_service
import io

router = APIRouter()

def load_csv_to_bq(file_content: bytes, table_id: str):
    """Loads CSV content directly to BigQuery using LoadJob."""
    client = bq_service.get_client()
    
    job_config = bq_service.bigquery.LoadJobConfig(
        source_format=bq_service.bigquery.SourceFormat.CSV,
        skip_leading_rows=1,
        autodetect=True, # For POC simplicity
        write_disposition=bq_service.bigquery.WriteDisposition.WRITE_APPEND
    )
    
    try:
        job = client.load_table_from_file(
            io.BytesIO(file_content),
            table_id,
            job_config=job_config
        )
        job.result()  # Waits for the job to complete
        print(f"Loaded {job.output_rows} rows into {table_id}")
    except Exception as e:
        print(f"Failed to load CSV to {table_id}: {e}")

@router.post("/csv/{data_type}")
async def upload_csv(data_type: str, file: UploadFile = File(...), background_tasks: BackgroundTasks = None):
    """
    Upload a CSV file for a specific data type.
    data_type options: patient-clinical, readmission, cost, census
    """
    valid_types = {
        "patient-clinical": "patient_clinical", 
        "readmission": "readmission_history", 
        "cost": "cost_history", 
        "census": "census_history"
    }
    
    if data_type not in valid_types:
        raise HTTPException(status_code=400, detail=f"Invalid data_type. Must be one of {list(valid_types.keys())}")
    
    table_name = valid_types[data_type]
    table_id = f"{bq_service.dataset_id}.{table_name}"
    
    content = await file.read()
    
    # In a real app, streaming large files to BQ is better than reading into memory.
    # But for 100k rows (~5MB), memory is fine.
    
    # Using background task so API responds quickly
    if background_tasks:
        background_tasks.add_task(load_csv_to_bq, content, table_id)
    
    return {"status": "processing", "message": f"Uploading {file.filename} to {table_id}"}
