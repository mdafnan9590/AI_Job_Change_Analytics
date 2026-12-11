# Project Summary
## AI-Powered Job Change Prediction & Workforce Analytics System

### 1. Introduction

The AI-Powered Job Change Prediction & Workforce Analytics System is a machine learning and data analytics project designed to analyze employee information and predict whether an employee is looking for a job change.

The project combines data analysis, machine learning, database management, and business intelligence to generate useful workforce insights.

### 2. Problem Statement

Organizations need to understand employee job-change intentions to support workforce planning and employee engagement.

This project uses HR analytics data and machine learning techniques to identify patterns associated with employees who are looking for a job change.

### 3. Project Objectives

- Analyze employee information and workforce characteristics.
- Clean and preprocess the HR dataset.
- Perform Exploratory Data Analysis (EDA).
- Apply feature engineering techniques.
- Build and evaluate machine learning models.
- Store and analyze employee data using MySQL.
- Develop interactive Power BI dashboards.
- Prepare a prediction API using the trained model.

### 4. Dataset Description

**Dataset:** HR Analytics – Job Change of Data Scientists

**Total Records:** 19,158

**Total Original Columns:** 14

Important columns include:
- enrollee_id
- city
- city_development_index
- gender
- relevent_experience
- enrolled_university
- education_level
- major_discipline
- experience
- company_size
- company_type
- last_new_job
- training_hours
- target

**Target Variable:**
- 0 – Not looking for a job change.
- 1 – Looking for a job change.

### 5. Project Implementation

#### Phase 1: Project Setup and Dataset Understanding

- Created the project folder structure.
- Collected and inspected the HR dataset.
- Identified the dataset columns and target variable.

#### Phase 2: Data Cleaning

- Checked missing values.
- Handled missing categorical values using Unknown.
- Checked duplicate records.
- Validated target values.
- Saved the cleaned dataset.

#### Phase 3: Exploratory Data Analysis

- Analyzed employee experience.
- Studied education levels and company sizes.
- Compared job-change intention across employee groups.
- Created visualizations to identify patterns.
- Documented important business insights.

#### Phase 4: Feature Engineering

- Identified numerical, nominal, and ordinal features.
- Applied StandardScaler to numerical features.
- Applied One-Hot Encoding to nominal features.
- Applied ordinal encoding to ordered features.
- Split data into training and testing sets using stratification.

#### Phase 5: Machine Learning

Three machine learning models were trained and compared:

1. Logistic Regression
2. Random Forest
3. Gradient Boosting

Random Forest hyperparameter tuning was performed using GridSearchCV.

**Final Tuned Random Forest Test Results:**

| Metric | Result |
|---|---:|
| Accuracy | 79.59% |
| Precision | 56.64% |
| Recall | 77.28% |
| F1-Score | 65.37% |

The tuned Random Forest model was selected as the final model based on the evaluation results.

#### Phase 6: MySQL Database Integration

- Created the hr_analytics database.
- Created the hr_employees table.
- Imported 19,158 employee records.
- Executed SQL queries to analyze employee information.
- Generated business insights using SQL.

#### Phase 7: Power BI Dashboard

Developed three interactive dashboard pages:

1. Workforce Overview
2. Employee Profile Analysis
3. Job Change & Workforce Insights

Created KPI cards, charts, slicers, and business insight sections.

### 6. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and machine learning |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine learning |
| MySQL | Database management |
| Power BI | Interactive dashboards |
| FastAPI | Planned prediction API |

### 7. Project Outcomes

- Analyzed 19,158 employee records.
- Completed data cleaning and preprocessing.
- Identified workforce patterns through EDA.
- Built and evaluated three machine learning models.
- Selected a tuned Random Forest model.
- Integrated employee data into MySQL.
- Developed three interactive Power BI dashboard pages.
- Prepared the project for prediction API integration.

### 8. Conclusion

The project demonstrates how machine learning and data analytics can be applied to HR workforce data.

It combines data preprocessing, exploratory analysis, predictive modeling, SQL analytics, and Power BI visualization in one system.

The project provides a foundation for understanding employee job-change intentions and supporting data-driven workforce analysis.

**Important:** The model predicts job-change intention based on the dataset. It does not guarantee that an employee will actually leave an organization.