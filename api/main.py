
from pathlib import Path

import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException

from api.schemas import EmployeeInput, PredictionResponse


# ---------------------------------------
# PROJECT PATHS
# ---------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = PROJECT_ROOT / "models"

PREPROCESSOR_PATH = MODEL_DIR / "final_preprocessor.pkl"
MODEL_PATH = MODEL_DIR / "tuned_random_forest.pkl"


# ---------------------------------------
# LOAD SAVED MODEL AND PREPROCESSOR
# ---------------------------------------

if not PREPROCESSOR_PATH.exists():
    raise FileNotFoundError(
        f"Preprocessor not found: {PREPROCESSOR_PATH}"
    )

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Trained model not found: {MODEL_PATH}"
    )

preprocessor = joblib.load(PREPROCESSOR_PATH)
model = joblib.load(MODEL_PATH)


# ---------------------------------------
# CREATE FASTAPI APPLICATION
# ---------------------------------------

app = FastAPI(
    title="AI Job Change Prediction API",
    description=(
        "An API that predicts employee job-change "
        "intention using a tuned Random Forest model."
    ),
    version="1.0.0"
)


# ---------------------------------------
# HOME ENDPOINT
# ---------------------------------------

@app.get("/")
def home():

    return {
        "message": "AI Job Change Prediction API is running!",
        "status": "success",
        "model": "Tuned Random Forest"
    }


# ---------------------------------------
# HEALTH CHECK ENDPOINT
# ---------------------------------------

@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "model_loaded": model is not None,
        "preprocessor_loaded": preprocessor is not None
    }


# ---------------------------------------
# PREDICTION ENDPOINT
# ---------------------------------------

@app.post(
    "/predict",
    response_model=PredictionResponse
)
def predict_job_change(employee: EmployeeInput):

    try:

        # Convert input into a DataFrame
        input_data = pd.DataFrame(
            [employee.model_dump()]
        )

        # Apply saved preprocessing
        processed_data = preprocessor.transform(input_data)

        # Convert sparse matrix to dense array if necessary
        if hasattr(processed_data, "toarray"):
            processed_data = processed_data.toarray()

        # Get exact feature names from the preprocessor
        feature_names = preprocessor.get_feature_names_out()

        # Create DataFrame with feature names
        processed_df = pd.DataFrame(
            processed_data,
            columns=feature_names
        )

        # Generate prediction
        prediction = int(
            model.predict(processed_df)[0]
        )

        # Calculate prediction probabilities
        probabilities = model.predict_proba(processed_df)[0]

        # Find probability for each class safely
        classes = list(model.classes_)

        no_change_index = classes.index(0)
        job_change_index = classes.index(1)

        probability_no_change = float(
            probabilities[no_change_index]
        )

        probability_job_change = float(
            probabilities[job_change_index]
        )

        # Generate prediction label
        if prediction == 1:

            prediction_label = "Looking for Job Change"

            message = (
                "The model predicts that this employee "
                "is looking for a job change."
            )

        else:

            prediction_label = "Not Looking for Job Change"

            message = (
                "The model predicts that this employee "
                "is not looking for a job change."
            )

        # Return API response
        return PredictionResponse(
            prediction=prediction,
            prediction_label=prediction_label,
            probability_job_change=round(
                probability_job_change, 4
            ),
            probability_no_job_change=round(
                probability_no_change, 4
            ),
            message=message
        )

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(error)}"
        )
