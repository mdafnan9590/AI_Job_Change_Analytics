# API Testing Results
## AI-Powered Job Change Prediction & Workforce Analytics System

### 1. Introduction

The FastAPI prediction service was developed to predict employee job-change intention using the tuned Random Forest model.

The API was tested using FastAPI Swagger UI.

### 2. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | API home |
| GET | /health | Health check |
| POST | /predict | Employee prediction |

### 3. Successful API Tests

| Test | Expected Result | Actual Result |
|---|---|---|
| API Home | API running message | Successful |
| Health Check | Model and preprocessor loaded | Successful |
| Prediction | HTTP 200 | Successful |
| Prediction Probability | Return both probabilities | Successful |

### 4. Prediction Test Result

Sample employee information was submitted through the POST /predict endpoint.

**Actual model response:**

- Prediction: 0
- Prediction Label: Not Looking for Job Change
- Job Change Probability: 28.11%
- No Job Change Probability: 71.89%
- HTTP Status: 200 OK

### 5. Input Validation Testing

The API was tested with invalid input values.

| Test Case | Input | Expected Status | Actual Status |
|---|---|---|---|
| City development index | 1.5 | 422 | 422 |
| Training hours | -10 | 422 | 422 |
| Missing required field | Gender omitted | 422 | 422 |

The API correctly rejected invalid numeric values using Pydantic validation.

### 6. Error Handling

The API returns HTTP 422 when submitted input does not satisfy the defined validation rules.

The GET request to /predict returns HTTP 405 because the prediction endpoint accepts POST requests only.

### 7. Conclusion

The FastAPI application successfully loads the saved preprocessing transformer and tuned Random Forest model.

Successful prediction requests return job-change predictions and probability values. Invalid numerical inputs are rejected through request validation.

The API provides an interface for integrating the machine learning model with a future user-facing application.

**Note:** Predictions represent estimated job-change intention, not confirmed employee resignation.