USE DATABASE cancer_analytics;
USE SCHEMA raw;

CREATE OR REPLACE TABLE patients_raw (
    patient_id STRING,
    patient_name STRING,
    gender STRING,
    age INT,
    country STRING,
    cancer_type STRING,
    cancer_stage STRING,
    diagnosis_date DATE
);

CREATE OR REPLACE TABLE providers_raw (
    provider_id STRING,
    provider_name STRING,
    specialty STRING,
    hospital STRING,
    city STRING
);

CREATE OR REPLACE TABLE encounters_raw (
    encounter_id STRING,
    patient_id STRING,
    provider_id STRING,
    visit_date DATE,
    visit_type STRING
);

CREATE OR REPLACE TABLE treatments_raw (
    treatment_id STRING,
    encounter_id STRING,
    cancer_type STRING,
    treatment_type STRING,
    treatment_cost NUMBER
);

CREATE OR REPLACE TABLE billing_raw (
    bill_id STRING,
    encounter_id STRING,
    insurance_provider STRING,
    billed_amount NUMBER,
    paid_amount NUMBER
);