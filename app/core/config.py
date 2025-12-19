import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Unified Healthcare POC"
    API_V1_STR: str = "/api/v1"
    GOOGLE_APPLICATION_CREDENTIALS: str
    GOOGLE_CLOUD_PROJECT: str
    BIGQUERY_DATASET: str

    class Config:
        env_file = ".env"

settings = Settings()
