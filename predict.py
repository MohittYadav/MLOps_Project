import joblib
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, 'artifacts/models/model.pkl')
SCALER_PATH = os.path.join(BASE_DIR, 'artifacts/processed/scaler.pkl')

LABELS = {1: 'Low', 2: 'Medium', 0: 'High'}

model = None
scaler = None


def load_artifacts():
    global model, scaler
    if model is None:
        print("Loading model...")
        model = joblib.load(MODEL_PATH)
    if scaler is None:
        print("Loading scaler...")
        scaler = joblib.load(SCALER_PATH)


def predict_from_list(input_data):
    load_artifacts()

    arr = np.array(input_data).reshape(1, -1)
    arr_scaled = scaler.transform(arr)
    prediction = model.predict(arr_scaled)[0]

    return LABELS.get(prediction, 'Unknown')