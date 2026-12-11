
-- ============================================================
-- PROJECT: AI-POWERED JOB CHANGE PREDICTION
-- PHASE 6: SQL AND MYSQL ANALYTICS
-- DATABASE: hr_analytics
-- TABLE: hr_employees
-- TOTAL RECORDS: 19,158
-- ============================================================

USE hr_analytics;


-- ============================================================
-- QUERY 1: TOTAL EMPLOYEE COUNT
-- ============================================================

SELECT
    COUNT(*) AS total_employees
FROM hr_employees;


-- ============================================================
-- QUERY 2: JOB CHANGE TARGET DISTRIBUTION
-- ============================================================

SELECT
    target,
    COUNT(*) AS employee_count,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM hr_employees), 2
    ) AS percentage
FROM hr_employees
GROUP BY target
ORDER BY target;


-- ============================================================
-- QUERY 3: EMPLOYEE DISTRIBUTION BY EDUCATION
-- ============================================================

SELECT
    education_level,
    COUNT(*) AS employee_count
FROM hr_employees
GROUP BY education_level
ORDER BY employee_count DESC;


-- ============================================================
-- QUERY 4: JOB CHANGE INTENTION BY GENDER
-- ============================================================

SELECT
    gender,
    target,
    COUNT(*) AS employee_count
FROM hr_employees
GROUP BY gender, target
ORDER BY gender, target;


-- ============================================================
-- QUERY 5: JOB CHANGE INTENTION BY EXPERIENCE
-- ============================================================

SELECT
    experience,
    target,
    COUNT(*) AS employee_count
FROM hr_employees
GROUP BY experience, target
ORDER BY
    CASE
        WHEN experience = '<1' THEN 0
        WHEN experience = '>20' THEN 22
        WHEN experience = 'Unknown' THEN 23
        ELSE CAST(experience AS UNSIGNED)
    END,
    target;


-- ============================================================
-- QUERY 6: JOB CHANGE INTENTION BY COMPANY SIZE
-- ============================================================

SELECT
    company_size,
    target,
    COUNT(*) AS employee_count
FROM hr_employees
GROUP BY company_size, target
ORDER BY company_size, target;


-- ============================================================
-- QUERY 7: TRAINING HOURS BY TARGET
-- ============================================================

SELECT
    target,
    COUNT(*) AS employee_count,
    ROUND(AVG(training_hours), 2) AS average_training_hours,
    MIN(training_hours) AS minimum_training_hours,
    MAX(training_hours) AS maximum_training_hours
FROM hr_employees
GROUP BY target
ORDER BY target;


-- ============================================================
-- QUERY 8: CITY DEVELOPMENT INDEX BY TARGET
-- ============================================================

SELECT
    target,
    COUNT(*) AS employee_count,
    ROUND(AVG(city_development_index), 4)
        AS average_city_development_index,
    ROUND(MIN(city_development_index), 4) AS minimum_index,
    ROUND(MAX(city_development_index), 4) AS maximum_index
FROM hr_employees
GROUP BY target
ORDER BY target;


-- ============================================================
-- QUERY 9: EXPERIENCE CATEGORIZATION USING CASE WHEN
-- ============================================================

SELECT
    experience,
    CASE
        WHEN experience IN ('<1', '1', '2')
            THEN 'Beginner'
        WHEN experience IN (
            '3', '4', '5', '6', '7', '8', '9', '10'
        )
            THEN 'Intermediate'
        WHEN experience IN (
            '11', '12', '13', '14', '15',
            '16', '17', '18', '19', '20', '>20'
        )
            THEN 'Experienced'
        ELSE 'Unknown'
    END AS experience_category,
    COUNT(*) AS employee_count
FROM hr_employees
GROUP BY experience, experience_category
ORDER BY employee_count DESC;


-- ============================================================
-- QUERY 10: EXPERIENCE GROUPS WITH MORE THAN 1000 EMPLOYEES
-- ============================================================

SELECT
    experience,
    COUNT(*) AS employee_count
FROM hr_employees
GROUP BY experience
HAVING COUNT(*) > 1000
ORDER BY employee_count DESC;


-- ============================================================
-- QUERY 11: TARGET 1 TRAINING HOURS VS OVERALL AVERAGE
-- ============================================================

SELECT
    ROUND(AVG(training_hours), 2)
        AS target_1_average_hours,
    (
        SELECT ROUND(AVG(training_hours), 2)
        FROM hr_employees
    ) AS overall_average_hours
FROM hr_employees
WHERE target = 1;


-- ============================================================
-- QUERY 12: TARGET 0 TRAINING HOURS VS OVERALL AVERAGE
-- ============================================================

SELECT
    ROUND(AVG(training_hours), 2)
        AS target_0_average_hours,
    (
        SELECT ROUND(AVG(training_hours), 2)
        FROM hr_employees
    ) AS overall_average_hours
FROM hr_employees
WHERE target = 0;


-- ============================================================
-- QUERY 13: EDUCATION-WISE JOB CHANGE PERCENTAGE
-- USING A COMMON TABLE EXPRESSION (CTE)
-- ============================================================

WITH education_analysis AS (
    SELECT
        education_level,
        COUNT(*) AS total_employees,
        SUM(CASE WHEN target = 1 THEN 1 ELSE 0 END)
            AS employees_looking_for_change
    FROM hr_employees
    GROUP BY education_level
)
SELECT
    education_level,
    total_employees,
    employees_looking_for_change,
    ROUND(
        employees_looking_for_change * 100.0 /
        total_employees, 2
    ) AS job_change_percentage
FROM education_analysis
ORDER BY job_change_percentage DESC;


-- ============================================================
-- QUERY 14: RANK COMPANY SIZES BY JOB CHANGE PERCENTAGE
-- USING WINDOW FUNCTION
-- ============================================================

WITH company_analysis AS (
    SELECT
        company_size,
        COUNT(*) AS total_employees,
        SUM(CASE WHEN target = 1 THEN 1 ELSE 0 END)
            AS employees_looking_for_change
    FROM hr_employees
    GROUP BY company_size
),
company_rates AS (
    SELECT
        company_size,
        total_employees,
        employees_looking_for_change,
        ROUND(
            employees_looking_for_change * 100.0 /
            total_employees, 2
        ) AS job_change_percentage
    FROM company_analysis
)
SELECT
    company_size,
    total_employees,
    employees_looking_for_change,
    job_change_percentage,
    RANK() OVER (
        ORDER BY job_change_percentage DESC
    ) AS company_rank
FROM company_rates
ORDER BY company_rank;


-- ============================================================
-- QUERY 15: RANK EXPERIENCE GROUPS BY JOB CHANGE PERCENTAGE
-- USING WINDOW FUNCTION
-- ============================================================

WITH experience_analysis AS (
    SELECT
        experience,
        COUNT(*) AS total_employees,
        SUM(CASE WHEN target = 1 THEN 1 ELSE 0 END)
            AS employees_looking_for_change
    FROM hr_employees
    WHERE experience <> 'Unknown'
    GROUP BY experience
),
experience_rates AS (
    SELECT
        experience,
        total_employees,
        employees_looking_for_change,
        ROUND(
            employees_looking_for_change * 100.0 /
            total_employees, 2
        ) AS job_change_percentage
    FROM experience_analysis
)
SELECT
    experience,
    total_employees,
    employees_looking_for_change,
    job_change_percentage,
    RANK() OVER (
        ORDER BY job_change_percentage DESC
    ) AS experience_rank
FROM experience_rates
ORDER BY experience_rank;

-- ============================================================
-- END OF PHASE 6 SQL ANALYTICS
-- ============================================================
