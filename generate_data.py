import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

OUTPUT_DIR = "generated_data"
os.makedirs(OUTPUT_DIR, exist_ok=True)
NUM_ROWS = 100000

def generate_patient_clinical():
    print("Generating Patient Clinical Data...")
    patient_ids = [f"P{i:06d}" for i in range(NUM_ROWS)]
    ages = np.random.randint(18, 90, NUM_ROWS)
    genders = np.random.choice(['M', 'F'], NUM_ROWS)
    diagnosis_codes = np.random.choice(['D50', 'E11', 'I10', 'J44', 'K21'], NUM_ROWS)
    
    # Simulate risk based on age and diagnosis
    risk_labels = []
    for i in range(NUM_ROWS):
        risk = 0.1
        if ages[i] > 60: risk += 0.3
        if diagnosis_codes[i] == 'I10': risk += 0.2
        if diagnosis_codes[i] == 'E11': risk += 0.1
        risk_labels.append(1 if random.random() < risk else 0)

    df = pd.DataFrame({
        'patient_id': patient_ids,
        'age': ages,
        'gender': genders,
        'diagnosis_code': diagnosis_codes,
        'risk_label': risk_labels
    })
    # Add some dummy JSON-like columns as strings for CSV simplicity, 
    # but BQ load might expect JSON. For CSV upload, flattened is better or stringified JSON.
    # We'll use simple columns for this POC data generation.
    df.to_csv(f"{OUTPUT_DIR}/patient_clinical.csv", index=False)

def generate_readmission():
    print("Generating Readmission Data...")
    patient_ids = [f"P{i:06d}" for i in range(NUM_ROWS)]
    visit_ids = [f"V{i:06d}" for i in range(NUM_ROWS)]
    admission_dates = [datetime(2023, 1, 1) + timedelta(days=random.randint(0, 365)) for _ in range(NUM_ROWS)]
    discharge_dates = [d + timedelta(days=random.randint(1, 14)) for d in admission_dates]
    
    readmitted = np.random.choice([0, 1], NUM_ROWS, p=[0.85, 0.15])
    
    df = pd.DataFrame({
        'patient_id': patient_ids,
        'visit_id': visit_ids,
        'admission_date': [d.date() for d in admission_dates],
        'discharge_date': [d.date() for d in discharge_dates],
        'readmitted': readmitted
    })
    df.to_csv(f"{OUTPUT_DIR}/readmission.csv", index=False)

def generate_cost():
    print("Generating Cost Data...")
    patient_ids = [f"P{i:06d}" for i in range(NUM_ROWS)]
    visit_ids = [f"V{i:06d}" for i in range(NUM_ROWS)]
    diagnosis_codes = np.random.choice(['D50', 'E11', 'I10'], NUM_ROWS)
    
    costs = []
    for code in diagnosis_codes:
        base = 1000
        if code == 'I10': base = 5000
        elif code == 'E11': base = 3000
        costs.append(base + random.uniform(0, 2000))

    df = pd.DataFrame({
        'patient_id': patient_ids,
        'visit_id': visit_ids,
        'diagnosis_code': diagnosis_codes,
        'total_cost': [round(c, 2) for c in costs]
    })
    df.to_csv(f"{OUTPUT_DIR}/cost.csv", index=False)

def generate_census():
    print("Generating Census Data...")
    # Generate daily data for 5 years (~1800 rows) instead of 100k for census time series
    # But user asked for 100k, so maybe hourly or multiple depts? 
    # Let's do multiple departments for 5 years to get closer to high volume, 
    # or just simple daily total for a *very* long time/many hospitals.
    # For POC realism, let's stick to daily data for 10 years for 5 departments.
    
    start_date = datetime(2020, 1, 1)
    end_date = datetime(2024, 12, 31)
    days = (end_date - start_date).days
    departments = ['ER', 'ICU', 'General', 'Pediatrics', 'Oncology']
    
    dates = []
    depts = []
    counts = []
    
    for _ in range(NUM_ROWS // len(departments) // 10): # Adjust to get large volume if strictly needed
        pass

    # Actually, for ARIMA, simple daily time series is best. 
    # Let's generate 4000 daily points (10 years) which is plenty for ARIMA. 
    # If user strictly wants 100,000, we could simulate minute-level or hourly.
    # Let's do Hourly for ~11 years to hit 100k.
    
    date_rng = pd.date_range(start='1/1/2015', periods=NUM_ROWS, freq='H')
    
    # Simulate seasonal pattern
    occupancy = []
    for dt in date_rng:
        base = 100
        # Yearly functionality
        base += 20 * np.sin(2 * np.pi * dt.dayofyear / 365)
        # Daily fluctuation
        base += 10 * np.sin(2 * np.pi * dt.hour / 24)
        noise = np.random.normal(0, 5)
        occupancy.append(int(base + noise))

    df = pd.DataFrame({
        'date': date_rng,
        'occupancy_count': occupancy
    })
    df.to_csv(f"{OUTPUT_DIR}/census.csv", index=False)

if __name__ == "__main__":
    generate_patient_clinical()
    generate_readmission()
    generate_cost()
    generate_census()
    print(f"Data generation complete. Files saved in {OUTPUT_DIR}")
