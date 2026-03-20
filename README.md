# 🩺 Cancer Analytics Platform – Oncology Care Pathway Analytics

## 📌 Overview

The **Cancer Analytics Platform** is a cloud-based data engineering and analytics solution designed to provide operational and financial insights across the oncology care lifecycle.

The system ingests healthcare datasets such as patient records, provider details, treatment data, and billing information, and transforms them into a structured Snowflake data warehouse for reporting and analytics.

This platform enables healthcare organizations to monitor:

* Patient volumes
* Cancer stage distribution
* Treatment patterns
* Provider performance
* Billing trends

---

## 🏗️ Architecture

**Data Flow (End-to-End Pipeline):**

```
CSV Files
   ↓
Snowflake Internal Stage (Cloud Storage)
   ↓
PySpark (Bronze Layer - Ingestion & Validation)
   ↓
Silver Layer (Data Cleaning + Quality Checks)
   ↓
Gold Layer (Star Schema - Fact & Dimension Tables)
   ↓
Snowflake SEMANTIC Views
   ↓
Streamlit Dashboard (Visualization Layer)
```

---

## ⚙️ Technology Stack

* **Programming:** Python, SQL
* **Data Processing:** PySpark
* **Data Warehouse:** Snowflake
* **Orchestration:** Apache Airflow (DAG-based pipeline)
* **Visualization:** Streamlit + Plotly
* **Modeling:** Star Schema (Fact & Dimension)
* **Data Governance:** RBAC, Masking Policies

---

## 📂 Data Warehouse Design

### ⭐ Star Schema

* **Fact Tables**

  * `fact_encounter`
  * `fact_billing`

* **Dimension Tables**

  * `dim_patient`
  * `dim_provider`
  * `dim_cancer`
  * `dim_treatment`

### 🔁 SCD Type 2

Implemented for:

* Patient history tracking
* Cancer catalog changes

---

## 🔄 Data Pipeline

### 🥉 Bronze Layer

* Raw data ingestion using PySpark
* Schema validation
* Initial loading into RAW tables

### 🥈 Silver Layer

* Data cleaning
* Data quality checks (valid/reject logic)
* Audit logging

### 🥇 Gold Layer

* Transformation into fact & dimension tables
* Business-level aggregations
* Creation of semantic views

---

## 📊 Dashboard Features

Built using Streamlit:

* KPI Metrics:

  * Total Patients
  * Avg Treatment Cost
  * Avg Survival Years
  * Avg Severity Score

* Visualizations:

  * Cancer Stage Distribution
  * Provider Performance
  * Billing Trends (Billed vs Paid)
  * Treatment Mix
  * Encounter Volume

* Filters:

  * Year
  * Country
  * Cancer Type
  * Cancer Stage

---

## 🔐 Data Governance

* Role-Based Access Control (RBAC)
* Masking Policies for sensitive data
* Secure Snowflake access

---

## 🚀 How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run PySpark jobs

```bash
python pyspark_jobs/bronze_ingestion.py
python pyspark_jobs/data_quality_checks.py
```

### 3. Run dashboard

```bash
python -m streamlit run dashboards/app.py
```

---

## 📌 Key Highlights

* End-to-end data pipeline implementation
* Real-world healthcare analytics use case
* Scalable cloud data warehouse design
* Interactive dashboard for business insights

---

## 👤 Author

**Venkateswara Reddy Kasa**
