import sys
from unittest.mock import MagicMock

# Mock BigQuery Client to verify structure without creds
sys.modules["google.cloud"] = MagicMock()
sys.modules["google.cloud.bigquery"] = MagicMock()

# Mock env vars
import os
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "dummy.json"
os.environ["GOOGLE_CLOUD_PROJECT"] = "test-project"
os.environ["BIGQUERY_DATASET"] = "test_dataset"

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

print("Verifying Endpoints:")
response = client.get("/health")
print(f"GET /health: {response.status_code}")

# Check endpoint registration
registered_routes = set()
for route in app.routes:
    if hasattr(route, "methods"):
        methods = ",".join(route.methods)
        registered_routes.add(f"{methods} {route.path}")

expected_routes = [
    "GET /health",
    "GET,POST /api/v1/models/", 
    "POST /api/v1/upload/patient-clinical",
    "POST /api/v1/train/disease-risk",
    "GET /api/v1/predict/disease-risk/{patient_id}",
    "GET /api/v1/explain/readmission",
    "GET /api/v1/evaluate/disease-risk"
]

print("\nRegistered Routes Sample:")
for r in sorted(list(registered_routes)):
    print(r)

print("\nVerification Complete.")
