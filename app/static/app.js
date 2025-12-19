const API_BASE = '/api/v1';

function switchTab(tabId) {
    document.querySelectorAll('.tab-content').forEach(el => el.classList.remove('active'));
    document.querySelectorAll('.nav-links li').forEach(el => el.classList.remove('active'));

    document.getElementById(`${tabId}-tab`).classList.add('active');
    event.currentTarget.classList.add('active');

    const titles = {
        'upload': 'Data Ingestion',
        'training': 'Model Training',
        'prediction': 'Prediction',
        'forecasting': 'Capacity Forecast',
        'explainability': 'Explainability'
    };
    document.getElementById('current-page').innerText = titles[tabId];
}

async function uploadFile(inputId, dataType) {
    const fileInput = document.getElementById(inputId);
    const file = fileInput.files[0];

    if (!file) {
        showToast('Please select a file first.', 'error');
        return;
    }

    const formData = new FormData();
    formData.append('file', file);

    showToast(`Uploading ${file.name}...`, 'info');

    try {
        const response = await fetch(`${API_BASE}/upload/csv/${dataType}`, {
            method: 'POST',
            body: formData
        });
        const result = await response.json();
        if (response.ok) {
            showToast('Upload successful! Data ingestion started.', 'success');
        } else {
            showToast(`Error: ${result.detail}`, 'error');
        }
    } catch (error) {
        console.error(error);
        showToast('Upload failed due to network error.', 'error');
    }
}

async function triggerTrain(modelType) {
    const logDiv = document.getElementById('training-log');
    logDiv.innerHTML += `> Starting training for ${modelType}...\n`;

    try {
        const response = await fetch(`${API_BASE}/train/${modelType}`, { method: 'POST' });
        const result = await response.json();

        if (response.ok) {
            logDiv.innerHTML += `> Job Started: ${JSON.stringify(result)}\n`;
            showToast('Training job initiated successfully.', 'success');
        } else {
            logDiv.innerHTML += `> Error: ${result.detail}\n`;
        }
    } catch (error) {
        logDiv.innerHTML += `> Network Error.\n`;
    }
}

async function runAllPredictions() {
    const patientId = document.getElementById('patient-id-input').value;
    if (!patientId) {
        showToast('Please enter a Patient ID.', 'error');
        return;
    }

    const resultsDiv = document.getElementById('prediction-results');
    resultsDiv.innerHTML = '<p>Loading predictions...</p>';

    const endpoints = [
        { name: 'Disease Risk', url: `predict/disease-risk/${patientId}` },
        { name: 'Readmission Prob', url: `predict/readmission/${patientId}` },
        { name: 'Cost Estimate', url: `predict/cost/${patientId}` }
    ];

    resultsDiv.innerHTML = '';

    for (const ep of endpoints) {
        try {
            const res = await fetch(`${API_BASE}/${ep.url}`);
            const data = await res.json();

            const card = document.createElement('div');
            card.className = 'action-card';
            card.innerHTML = `<h3>${ep.name}</h3><pre>${JSON.stringify(data, null, 2)}</pre>`;
            resultsDiv.appendChild(card);
        } catch (e) {
            const card = document.createElement('div');
            card.className = 'action-card';
            card.innerHTML = `<h3>${ep.name}</h3><p style="color:red">Not Found / Error</p>`;
            resultsDiv.appendChild(card);
        }
    }
}

async function getForecast() {
    const div = document.getElementById('forecast-results');
    div.innerHTML = 'Loading forecast...';

    try {
        const res = await fetch(`${API_BASE}/forecast/capacity`);
        const data = await res.json();

        let html = '<table><thead><tr><th>Date</th><th>Occupancy</th><th>Confidence</th></tr></thead><tbody>';
        data.predictions.slice(0, 10).forEach(row => {
            html += `<tr>
                <td>${row.forecast_timestamp || row.date}</td>
                <td>${Math.round(row.forecast_value || row.predicted_occupancy)}</td>
                <td>${row.confidence_level || 'N/A'}</td>
            </tr>`;
        });
        html += '</tbody></table>';
        div.innerHTML = html;
    } catch (e) {
        div.innerHTML = 'Error loading forecast.';
    }
}

async function getExplanation(type) {
    const div = document.getElementById('explanation-results');
    div.innerHTML = 'Loading explanations...';
    try {
        const res = await fetch(`${API_BASE}/explain/${type}`);
        const data = await res.json();
        div.innerHTML = `<pre>${JSON.stringify(data, null, 2)}</pre>`;
    } catch (e) {
        div.innerHTML = 'Error loading explanations.';
    }
}

function showToast(message, type) {
    const container = document.getElementById('notification-area');
    const toast = document.createElement('div');
    toast.className = 'toast';
    toast.style.borderColor = type === 'error' ? '#ef4444' : '#10b981';
    toast.innerText = message;

    container.appendChild(toast);
    setTimeout(() => toast.remove(), 4000);
}
