# SQL Business Insights Report
## AI-Powered Job Change Prediction & Workforce Analytics System

### 1. Project Overview

This project uses the HR Analytics – Job Change of Data Scientists dataset to analyze employee job-change intentions using MySQL.

The dataset contains **19,158 employee records** and 14 columns. SQL queries were used to analyze employee demographics, education, experience, company size, training hours, and job-change intention.

### 2. SQL Analysis Completed

A total of 15 SQL queries were executed successfully.

The analysis covered:

1. Total employee count.
2. Job-change target distribution.
3. Education-level distribution.
4. Gender-wise job-change analysis.
5. Experience-wise job-change analysis.
6. Company-size analysis.
7. Average training hours by target.
8. City development index by target.
9. Experience grouping using CASE WHEN.
10. GROUP BY with HAVING.
11. Subquery comparing target 1 training hours with the overall average.
12. Subquery comparing target 0 training hours with the overall average.
13. CTE-based education analysis.
14. CTE and RANK analysis of company size.
15. CTE and RANK analysis of experience.

### 3. Key Business Insights

#### Insight 1: Overall Job-Change Intention

- Total employees: 19,158
- Not looking for a job change (target 0): 14,381 (75.07%)
- Looking for a job change (target 1): 4,777 (24.93%)

Approximately one-fourth of the employees in this dataset indicated an intention to change jobs.

#### Insight 2: Education-Level Analysis

- Graduate: 27.98% job-change intention.
- Masters: 21.44%.
- High School: 19.53%.
- PhD: 14.01%.
- Primary School: 13.31%.

Graduate employees recorded the highest job-change intention percentage among the listed education categories.

#### Insight 3: Experience Analysis

- Less than one year: 45.40%.
- One year: 42.44%.
- Two years: 33.19%.
- More than 20 years: 15.31%.

Employees with less than one year of experience showed a higher job-change intention percentage than the other experience groups.

#### Insight 4: Company-Size Analysis

- Unknown company size: 40.59%.
- 10–49 employees: 23.39%.
- 10,000+ employees: 19.07%.
- 5,000–9,999 employees: 18.12%.
- 50–99 employees: 17.68%.

The Unknown category has the highest percentage, but it represents missing company-size information and should not be interpreted as an actual company-size group.

#### Insight 5: Training-Hours Analysis

- Overall average training hours: 65.37.
- Target 0 average: 66.11.
- Target 1 average: 63.12.

Employees looking for a job change had a slightly lower average number of training hours than the overall dataset.

#### Insight 6: City Development Index

- Target 0 average index: 0.8531.
- Target 1 average index: 0.7557.

Employees looking for a job change had a lower average city development index in this dataset.

### 4. SQL Concepts Practiced

The project demonstrated the use of:

- SELECT and WHERE
- COUNT, SUM, AVG, MIN, MAX
- GROUP BY and ORDER BY
- CASE WHEN
- HAVING
- Subqueries
- Common Table Expressions (CTEs)
- RANK() window function
- Percentage calculations

### 5. Business Recommendations

1. Organizations can study the needs and career expectations of employees with less experience.
2. Employers can review career-development opportunities for graduate employees.
3. Organizations should maintain complete employee and company information to improve workforce analysis.
4. Training programs can be evaluated alongside employee engagement and career-development initiatives.
5. Workforce planning should consider employee job-change intentions when designing retention strategies.

### 6. Conclusion

The SQL analysis successfully processed and analyzed all 19,158 employee records in MySQL.

The analysis identified differences in job-change intention across education, experience, company size, training hours, and city development index.

These findings can support workforce analytics and provide useful inputs for the next stage of the project: Power BI dashboard development.

### 7. Important Limitations

- The target variable represents stated job-change intention, not confirmed resignation.
- Unknown categories represent missing information.
- The observed relationships do not establish cause and effect.
- Percentages describe this dataset and should not automatically be generalized to all employees.

**Project Status:** Phase 6 – MySQL SQL Analytics Completed (15/15 queries).