from pydantic import BaseModel
from typing import List, Optional
from datetime import date

class PatientClinicalData(BaseModel):
    patient_id: str
    age: int
    gender: str
    diagnosis_code: str
    lab_results: dict  # Dynamic dict for various lab values
    vital_signs: dict

class ReadmissionData(BaseModel):
    patient_id: str
    visit_id: str
    admission_date: date
    discharge_date: date
    diagnosis_code: str
    readmitted: bool 

class CostData(BaseModel):
    patient_id: str
    visit_id: str
    diagnosis_code: str
    treatment_code: str
    total_cost: float

class CensusData(BaseModel):
    date: date
    department: str
    occupancy_count: int
    total_beds: int
