# AI-Powered Job Change Prediction & Workforce Analytics System

## 1. Project Overview

The **AI-Powered Job Change Prediction & Workforce Analytics System** is a machine learning and data analytics project designed to analyze workforce information and predict whether a data science professional is likely to look for a new job.

The system uses historical HR data, machine learning algorithms, interactive dashboards, and data visualization to provide useful insights into employee job-change intentions.

It helps HR professionals understand workforce patterns and make data-driven decisions.

## 2. Project Objectives

- Analyze employee and workforce data.
- Identify patterns related to job-change intention.
- Predict job-change intention using machine learning.
- Visualize workforce information through interactive dashboards.
- Generate meaningful business insights.
- Provide predictions through a web-based application.

## 3. Dataset Information

**Dataset:** HR Analytics – Job Change of Data Scientists

**Source:** Kaggle – Arashnic

**Dataset Link:** https://www.kaggle.com/datasets/arashnic/hr-analytics-job-change-of-data-scientists

**Dataset Details:**
- Total Records: 19,158
- Total Original Features: 14
- Target Variable: `target`

**Target Variable:**
- `0` – Not looking for a job change.
- `1` – Looking for a job change.

## 4. Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn |
| Database | MySQL |
| Business Intelligence | Power BI |
| Backend API | FastAPI |
| Frontend Dashboard | Streamlit |
| Development Environment | VS Code |
| Version Control | Git and GitHub |

## 5. Machine Learning Model

The project uses a **Tuned Random Forest Classifier** to predict job-change intention.

The model is trained using historical employee information and processed features.

### Model Evaluation Results

| Metric | Score |
|---|---:|
| Accuracy | 79.59% |
| Precision | 56.64% |
| Recall | 77.28% |
| F1-Score | 65.37% |
| Cross-Validation F1 | 62.94% |

These results are from the project's reported evaluation. They should be interpreted with the evaluation methodology and class imbalance in mind.

## 6. Dashboard Features

The Streamlit dashboard contains the following pages:

1. Workforce Overview
2. Candidate Analytics
3. Job Change Analysis
4. Training & Career Insights
5. Geographic Analytics
6. Business Insights
7. Machine Learning Model Insights
8. AI Job Change Prediction

### Key Features

- Interactive workforce filters.
- Dynamic KPI cards.
- Employee demographic analysis.
- Job-change intention analysis.
- Training and career insights.
- Geographic analysis.
- Machine learning model evaluation.
- AI-based candidate prediction.
- Probability scores for predictions.

## 7. Project Architecture

The project follows a modular architecture.

```text
AI_Job_Change_Analytics/
│
├── api/
│   ├── main.py
│   └── schemas.py
│
├── app/
│   ├── app.py
│   ├── components/
│   ├── utils/
│   └── styles/
│
├── data/
│   ├── processed/
│   └── raw/
│
├── models/
│   ├── final_preprocessor.pkl
│   └── tuned_random_forest.pkl
│
├── reports/
│
├── sql/
│
├── src/
│
├── tests/
│
├── requirements.txt
├── start_dashboard.bat
└── README.md
```

## 8. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/mdafnan9590/AI_Job_Change_Analytics.git
```

### Step 2: Open the Project Folder

```bash
cd AI_Job_Change_Analytics
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Start the Application

Run the startup file:

```powershell
.\start_dashboard.bat
```

This starts the FastAPI backend and Streamlit dashboard.

### Step 7: Open the Dashboard

Open the local URL displayed in the terminal.

The default Streamlit address is:

```text
http://localhost:8501
```

If Streamlit selects another port, use the URL displayed in your terminal.

## 9. API Information

The project uses FastAPI for machine learning predictions.

**API Base URL:**

```text
http://127.0.0.1:8000
```

**Available Endpoints:**

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API information |
| GET | `/health` | Check API and model status |
| POST | `/predict` | Generate job-change prediction |

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## 10. Database and Power BI

MySQL is used to store and query HR analytics data.

**Database Name:** `hr_analytics`

**Table Name:** `hr_employees`

Power BI is used to create interactive business intelligence reports, KPI cards, charts, and workforce analysis pages.

## 11. Expected Benefits

- Helps understand workforce trends.
- Identifies employee groups with higher job-change intention.
- Supports HR planning and decision-making.
- Provides interactive data exploration.
- Demonstrates the practical use of machine learning in HR analytics.

## 12. Important Note

This project predicts job-change intention based on historical dataset patterns. It does not determine whether an employee will actually leave their job.

Predictions are estimates and should not be used as the sole basis for employment decisions.

## 13. Future Enhancements

- Deploy the application to a cloud platform.
- Integrate real-time HR data.
- Improve model performance and validation.
- Add automated workforce reports.
- Develop advanced HR recommendation features.

## 14. Author

**Project Title:** AI-Powered Job Change Prediction & Workforce Analytics System

**Domain:** Data Science, Artificial Intelligence, Machine Learning and HR Analytics

**Programming Language:** Python

**Project Type:** Academic Capstone Project
