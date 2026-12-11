# API Documentation
## AI-Powered Job Change Prediction & Workforce Analytics System

### 1. Project Overview

This project uses a machine learning model to predict whether an employee is looking for a job change.

The prediction service is developed using FastAPI and the tuned Random Forest model.

### 2. Technologies Used

- Python
- FastAPI
- Uvicorn
- Pandas
- Scikit-learn
- Joblib
- Pydantic

### 3. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Checks API home |
| GET | /health | Checks model and preprocessor status |
| POST | /predict | Predicts employee job-change intention |

### 4. Input Features

The prediction endpoint accepts the following employee details:

- City
- City Development Index
- Gender
- Relevant Experience
- Enrolled University
- Education Level
- Major Discipline
- Experience
- Company Size
- Company Type
- Last New Job
- Training Hours

### 5. Prediction Output

The API returns:

- Prediction (0 or 1)
- Prediction label
- Probability of job change
- Probability of no job change
- Prediction message

### 6. Model Information

- Algorithm: Tuned Random Forest
- Preprocessor: Saved Scikit-learn preprocessing pipeline
- Model format: Pickle using Joblib

### 7. API Testing

The API was tested using FastAPI Swagger UI.

All successful prediction and input validation tests passed.

### 8. Conclusion

The API successfully connects the trained machine learning model with a REST API interface. It can be integrated with a Streamlit application to provide an interactive employee prediction system.

Predictions estimate job-change intention and should not be treated as confirmed employee resignation.