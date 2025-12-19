from fastapi import APIRouter, HTTPException
from typing import List, Any
from app.services.bigquery_service import bq_service

router = APIRouter()

@router.get("/", response_model=List[Any])
def list_models():
    """
    List available BQML models in the dataset.
    """
    models = bq_service.list_models()
    return models

@router.get("/{model_name}/metadata", response_model=Any)
def get_model_metadata(model_name: str):
    """
    Get metadata for a specific model.
    """
    metadata = bq_service.get_model_metadata(model_name)
    if not metadata:
        raise HTTPException(status_code=404, detail=f"Model {model_name} not found")
    return metadata

@router.delete("/{model_name}")
def delete_model(model_name: str):
    """
    Delete a model from the registry.
    """
    success = bq_service.delete_model(model_name)
    if not success:
         raise HTTPException(status_code=500, detail=f"Failed to delete model {model_name}")
    return {"status": "success", "message": f"Model {model_name} deleted"}
