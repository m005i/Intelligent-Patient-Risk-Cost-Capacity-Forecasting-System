from google.cloud import bigquery
from google.api_core.exceptions import GoogleAPICallError
from app.core.config import settings
from typing import List, Dict, Any, Optional

class BigQueryService:
    def __init__(self):
        self.client = bigquery.Client(project=settings.GOOGLE_CLOUD_PROJECT)
        self.dataset_id = f"{settings.GOOGLE_CLOUD_PROJECT}.{settings.BIGQUERY_DATASET}"
        self.bigquery = bigquery

    def get_client(self) -> bigquery.Client:
        return self.client

    def list_models(self) -> List[Dict[str, Any]]:
        """Lists all models in the specified dataset."""
        try:
            models = self.client.list_models(self.dataset_id)
            model_list = []
            for model in models:
                model_list.append({
                    "model_id": model.model_id,
                    "created": model.created.isoformat() if model.created else None,
                    "type": model.model_type,
                    "description": model.description
                })
            return model_list
        except GoogleAPICallError as e:
            print(f"Error listing models: {e}")
            return []

    def get_model_metadata(self, model_name: str) -> Optional[Dict[str, Any]]:
        """Retrieves metadata for a specific model."""
        try:
            model_ref = self.client.dataset(settings.BIGQUERY_DATASET).model(model_name)
            model = self.client.get_model(model_ref)
            return {
                "model_id": model.model_id,
                "created": model.created.isoformat() if model.created else None,
                "type": model.model_type,
                "description": model.description,
                "training_runs": len(model.training_runs) if model.training_runs else 0,
                # Add more metadata as needed
            }
        except Exception as e:
            # Return specific error or None if not found
            print(f"Error getting model {model_name}: {e}")
            return None

    def delete_model(self, model_name: str) -> bool:
        """Deletes a model."""
        try:
            self.client.delete_model(
                f"{self.dataset_id}.{model_name}",
                delete_contents=True,
                not_found_ok=True
            )
            return True
        except Exception as e:
            print(f"Error deleting model {model_name}: {e}")
            return False

bq_service = BigQueryService()
