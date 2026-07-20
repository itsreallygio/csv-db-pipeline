# CSV-to-PostgreSQL ETL Pipeline

## Overview

This project demonstrates an end-to-end ETL (Extract, Transform, Load) pipeline built with Python, pandas, PostgreSQL, and SQLAlchemy.

The pipeline extracts raw CSV data, performs data cleaning and transformation, loads the cleaned dataset into PostgreSQL, and enables SQL-based analysis for generating insights.

## Project Goals

* Build a modular ETL pipeline using Python
* Practice data cleaning and transformation with pandas
* Load structured data into a PostgreSQL database
* Perform analytical SQL queries on relational data
* Apply software engineering best practices such as modular design and version control

## Tech Stack

* Python
* pandas
* PostgreSQL
* SQLAlchemy
* psycopg2
* SQL
* Git/GitHub

## Dataset

**AI Student Impact Dataset**

The dataset contains information about student academic performance, AI tool usage, study habits, skill retention, burnout risk, and related educational metrics.

### Key Fields

* student_id
* major_category
* year_of_study
* pre_semester_gpa
* weekly_genai_hours
* primary_use_case
* prompt_engineering_skill
* tool_diversity
* paid_subscription
* traditional_study_hours
* perceived_ai_dependency
* institutional_policy
* anxiety_level_during_exams
* post_semester_gpa
* skill_retention_score
* burnout_risk_level

---

## Project Structure

```text
csv-db-pipeline/
│
├── data/
│   ├── raw/
│   │   └── ai_student_impact_dataset.csv
│   │
│   └── cleaned/
│       └── ai_student_impact_dataset_clean.csv
│
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── sql/
│   ├── row_count.sql
│   ├── summary_statistics.sql
│   ├── average_gpa_by_major.sql
│   ├── average_gpa_by_year.sql
│   ├── genai_usage_by_major.sql
│   ├── ai_dependency_vs_gpa.sql
│   ├── missing_values_check.sql
│   ├── top_10_students.sql
│   └── gpa_improvement.sql
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ETL Workflow

### 1. Extract

The extraction stage reads the raw CSV dataset and loads it into a pandas DataFrame.

**Responsibilities**

* Read source CSV file
* Validate dataset accessibility
* Return raw DataFrame for processing

### 2. Transform

The transformation stage cleans and standardizes the dataset.

**Current Transformations**

* Standardized column names
* Removed duplicate records
* Identified missing values
* Logged row counts before and after cleaning

### 3. Load

The loading stage inserts the cleaned dataset into PostgreSQL.

**Responsibilities**

* Establish database connection using SQLAlchemy
* Load DataFrame into PostgreSQL
* Verify successful data insertion
* Validate row counts

---

## Database

### Database Name

```text
student_analytics
```

### Table Name

```text
ai_student_impact_data_table
```

---

## Example Analytics Queries

### Average GPA by Major

```sql
SELECT
    major_category,
    ROUND(AVG(post_semester_gpa)::numeric, 2) AS average_gpa
FROM ai_student_impact_data_table
GROUP BY major_category
ORDER BY average_gpa DESC;
```

### GPA Improvement

```sql
SELECT
    ROUND(
        AVG(post_semester_gpa - pre_semester_gpa)::numeric,
        2
    ) AS average_gpa_change
FROM ai_student_impact_data_table;
```

### AI Dependency 

```sql
SELECT
    perceived_ai_dependency,
    ROUND(AVG(post_semester_gpa)::numeric, 2) AS average_gpa
FROM ai_student_impact_data_table
GROUP BY perceived_ai_dependency
ORDER BY perceived_ai_dependency;
```

---

## Skills Demonstrated

### Data Engineering

* ETL Pipeline Development
* Data Ingestion
* Data Transformation
* Data Validation
* Database Loading

### Data Analysis

* SQL Aggregations
* Data Exploration
* KPI Analysis
* Relational Database Querying

### Software Engineering

* Object-Oriented Programming
* Modular Project Structure
* Version Control with Git
* Documentation

---

## Resume Description

Engineered a CSV-to-PostgreSQL ETL pipeline with automated data extraction, transformation, validation, and database loading using Python, pandas, PostgreSQL, and SQLAlchemy.
