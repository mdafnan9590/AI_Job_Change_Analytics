
# AI-Powered Job Change Prediction & Workforce Analytics System

## Exploratory Data Analysis – Business Insights

### 1. Dataset Overview
- Total records: 19,158
- Total columns: 14
- Target variable: `target`
- Target 0: Not looking for a job change
- Target 1: Looking for a job change

### 2. Key Business Insights

**Insight 1: Target Distribution**
- 75.07% of candidates are not looking for a job change.
- 24.93% of candidates are looking for a job change.
- The target classes are imbalanced.
- Model evaluation should consider precision, recall and F1-score, not accuracy alone.

**Insight 2: Gender**
- The Unknown gender category has the highest target 1 proportion at 30.81%.
- Female: 26.33%.
- Male: 22.78%.
- Unknown represents missing gender information, not a real gender category.

**Insight 3: Education**
- Graduate candidates have a target 1 proportion of 27.98%.
- PhD candidates have a proportion of 14.01%.
- These are descriptive differences and do not establish that education causes job-change intention.

**Insight 4: Experience**
- Candidates with less than one year of experience have a target 1 proportion of 45.40%.
- Candidates with more than 20 years of experience have a proportion of 15.31%.
- Job-change intention generally shows a decreasing pattern as experience increases, although the pattern is not perfectly consistent.

**Insight 5: Company Size**
- The Unknown company-size category has a target 1 proportion of 40.59%.
- Among known company sizes, the 10–49 employee category has the highest proportion at 23.39%.
- Missing company-size information should be interpreted separately from actual company sizes.

**Insight 6: Training Hours**
- Average training hours for target 0: 66.11.
- Average training hours for target 1: 63.12.
- The difference is small, suggesting training hours alone may not strongly distinguish the two groups.

**Insight 7: City Development Index**
- Average index for target 0: 0.8531.
- Average index for target 1: 0.7557.
- Candidates in the target 1 group have a lower average city development index in this dataset.

**Insight 8: Correlation Analysis**
- City development index and target: -0.3417.
- Training hours and target: -0.0216.
- City development index and training hours: 0.0019.
- City development index has a stronger linear association with the target than training hours among these numerical features.

### 3. Overall Conclusion

The EDA indicates that experience and city development index show useful differences between candidates with and without job-change intention. Training hours show only a small difference. The target variable is imbalanced, so suitable evaluation metrics and class-imbalance handling should be considered during model development.

These findings describe patterns in the dataset. They do not prove that any feature causes a candidate to change jobs.

### 4. Limitations
- Several categorical columns contain missing information represented as Unknown.
- Correlation analysis covered only the three numerical columns selected for this analysis.
- Correlation does not establish causation.
- Small categories should be interpreted carefully.
- The target represents job-change intention, not confirmed resignation.
