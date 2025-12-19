# Unified Healthcare POC

## Overview
This platform is an **Intelligent Patient Risk, Cost & Capacity Forecasting System** built with **FastAPI** and **Google BigQuery ML**.

It demonstrates:
*   **Disease Risk Prediction** (AutoML Classifier)
*   **Readmission Probability** (Logistic Regression)
*   **Treatment Cost Estimation** (Boosted Tree Regressor)
*   **Capacity Forecasting** (ARIMA Plus)

---

## 🚀 Quick Start

### 1. Prerequisites
*   Google Cloud Project with BigQuery enabled.
*   Service Account Key (JSON) with BigQuery Admin roles.
*   Python 3.10+ installed.

### 2. Installation
1.  **Clone the repository** (if applicable) or navigate to the project folder.
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Configure Credentials**:
    Edit the `.env` file in the root directory:
    ```ini
    GOOGLE_APPLICATION_CREDENTIALS="path/to/your/service-account-key.json"
    GOOGLE_CLOUD_PROJECT="your-project-id"
    BIGQUERY_DATASET="healthcare_poc"
    ```

### 3. Generate Test Data
Create 100k synthetic records for testing:
```bash
python generate_data.py
```
*   Output: `generated_data/` folder containing CSVs for clinical, readmission, cost, and census data.

### 4. Run the Platform
Start the FastAPI server:
```bash
python main.py
```
*   **Dashboard**: Open [http://localhost:8000](http://localhost:8000)
*   **API Docs**: Open [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 🖥️ UI Dashboard Guide

The premium dashboard allows you to control the entire pipeline:

1.  **Data Ingestion**:
    *   Navigate to the **Data Ingestion** tab.
    *   Use the upload cards to select the CSV files generated in Step 3.
    *   Click **Upload** to stream data directly into BigQuery.

2.  **Model Training**:
    *   Navigate to the **Model Training** tab.
    *   Click **Train Model** for each of the 4 model types.
    *   BigQuery will start training (this may take a few minutes depending on data size).

3.  **Real-time Prediction**:
    *   Navigate to **Prediction**.
    *   Enter a **Patient ID** (e.g., `P000001` from the generated data).
    *   View real-time scores for Risk, Readmission, and Cost.

4.  **Forecasting**:
    *   Navigate to **Capacity Forecast**.
    *   View the 30-day bed occupancy forecast graph (data table in POC).

5.  **Explainability**:
    *   Navigate to **Explainability**.
    *   View feature attribution to understand *why* a model made a prediction.

---

## 🛠️ Project Structure

*   `app/api/endpoints/`: API logic for Ingestion, Training, Prediction.
*   `app/core/queries.py`: Centralized library of **BigQuery SQL** templates.
*   `app/services/bigquery_service.py`: Google Cloud BigQuery client wrapper.
*   `app/static/`: Frontend assets (HTML/CSS/JS).
*   `main.py`: Application entry point.

---

## 📡 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| **POST** | `/api/v1/upload/csv/{type}` | Upload CSV data (clinical, readmission, cost, census) |
| **POST** | `/api/v1/train/{model}` | Trigger BQML training job |
| **GET** | `/api/v1/predict/disease-risk/{id}` | Predict disease risk for a patient |
| **GET** | `/api/v1/forecast/capacity` | Forecast bed capacity |
| **GET** | `/api/v1/explain/readmission` | Get model explanations |
