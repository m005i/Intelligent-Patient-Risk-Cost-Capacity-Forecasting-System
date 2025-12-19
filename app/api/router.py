from fastapi import APIRouter

api_router = APIRouter()

from app.api.endpoints import registry, ingestion, training, prediction, explanation, evaluation, upload_csv

api_router.include_router(registry.router, prefix="/models", tags=["models"])
api_router.include_router(ingestion.router, prefix="/upload", tags=["ingestion"])
api_router.include_router(upload_csv.router, prefix="/upload", tags=["csv_upload"])
api_router.include_router(training.router, prefix="/train", tags=["training"])
api_router.include_router(prediction.router, prefix="/predict", tags=["prediction"])
api_router.include_router(prediction.forecast_router, prefix="/forecast", tags=["forecasting"])
api_router.include_router(explanation.router, prefix="/explain", tags=["explainability"])
api_router.include_router(evaluation.router, prefix="/evaluate", tags=["evaluation"])
