# Power BI Business Insights Report
## AI-Powered Job Change Prediction & Workforce Analytics System

### 1. Project Overview

This Power BI dashboard analyzes employee information from the HR Analytics – Job Change of Data Scientists dataset.

The main objective is to understand employee job-change intentions, explore workforce characteristics, and identify patterns that can help organizations make better workforce planning decisions.

**Tools Used:**
- Power BI Desktop
- MySQL
- HR Analytics Dataset
- DAX (Data Analysis Expressions)

**Dataset:** 19,158 employee records.

**Target Column:**
- 0 – Not looking for a job change
- 1 – Looking for a job change

### 2. Dashboard Pages

The Power BI report contains three interactive dashboard pages.

#### Page 1: Workforce Overview

**Objective:** Provide an overall summary of the workforce and employee job-change intentions.

**Visualizations included:**
- Total Employees KPI Card
- Job Change Employees KPI Card
- Job Change Rate KPI Card
- Not Looking for Change KPI Card
- Job Change Distribution Donut Chart
- Employee Target Distribution Chart
- Gender Distribution Chart
- Education Level, Gender, and Experience slicers

**Key Results:**

| KPI | Value |
|---|---:|
| Total Employees | 19,158 |
| Job Change Employees | 4,777 |
| Not Looking for Change | 14,381 |
| Job Change Rate | 24.93% |

**Insight:**

Approximately 24.93% of employees in the dataset are looking for a job change, while 75.07% are not looking for a job change.

#### Page 2: Employee Profile Analysis

**Objective:** Understand employee demographics, education, experience, and company-related characteristics.

**Visualizations included:**
- Education Level Distribution
- Experience Distribution
- Company Size Distribution
- Company Type Distribution
- Gender Slicer
- Education Level Slicer

**Key Findings:**

1. Graduate employees represent the largest education group, with 11,598 records.
2. Master's degree holders account for 4,361 records.
3. Employees have different levels of professional experience, ranging from less than one year to more than twenty years.
4. The dataset contains missing company size and company type information, represented as Unknown during preprocessing.

**Insight:**

Employee profiles vary across education, experience, and company characteristics. These factors provide useful context for analyzing workforce patterns.

#### Page 3: Job Change & Workforce Insights

**Objective:** Analyze job-change intention across different employee groups and compare workforce indicators.

**Visualizations included:**
- Job Change Rate by Education Level
- Job Change Rate by Experience
- Job Change Rate by Company Size
- Job Change Rate by Gender
- Average Training Hours by Target
- Average City Development Index by Target
- Education Level, Gender, and Company Size slicers

**Key Business Insights:**

1. **Experience:** Employees with less than one year of experience have a job-change intention rate of approximately 45.40%, the highest among the reported experience categories.

2. **City Development Index:** Employees looking for a job change have an average city development index of 0.7557, compared with 0.8531 for employees not looking for a job change.

3. **Training Hours:** Employees looking for a job change have an average of 63.12 training hours, while employees not looking for a job change have an average of 66.11 hours.

4. **Education:** Graduate employees have a job-change intention rate of approximately 27.98%.

**Insight:**

The analysis indicates differences in job-change intention across employee experience, education, and other workforce characteristics. These are statistical associations and do not establish that any particular factor causes employees to seek a job change.

### 3. Interactive Dashboard Features

The report includes interactive slicers to explore employee groups.

- Education Level
- Gender
- Experience
- Company Size

Users can select different categories and observe how the KPI cards and charts change.

The dashboard also provides visual interactions between charts to support detailed analysis.

### 4. Data Source and Integration

The HR employee dataset was imported into MySQL and connected to Power BI.

**Database:** hr_analytics

**Table:** hr_employees

**Total Records:** 19,158

Power BI uses the MySQL employee data to create KPI cards, charts, and interactive reports.

### 5. Business Recommendations

Based on the dashboard findings, the following recommendations can be considered:

1. Organizations can pay additional attention to employees with less than one year of experience.
2. HR teams can review employee training and development opportunities.
3. Organizations can conduct employee feedback surveys to understand job-change intentions.
4. HR departments can analyze workforce patterns across education, experience, gender, and company size.
5. Organizations should use these insights alongside employee feedback and other HR information before making workforce decisions.

### 6. Conclusion

The Power BI dashboard successfully provides an interactive analysis of 19,158 employee records.

It presents overall workforce statistics, employee profile distributions, and job-change intention patterns through three dashboard pages.

The dashboard helps users explore workforce data, identify important trends, and support data-driven HR analysis.

This Power BI report is an important component of the AI-Powered Job Change Prediction & Workforce Analytics System.

**Note:** Job-change intention represents the employee's stated intention in the dataset. It does not confirm actual resignation or future employment decisions.