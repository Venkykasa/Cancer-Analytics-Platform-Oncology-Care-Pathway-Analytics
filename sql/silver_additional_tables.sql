USE DATABASE cancer_analytics;
USE SCHEMA dw;

-- =====================================
-- 1. PROVIDER DIMENSION
-- =====================================
CREATE OR REPLACE TABLE dim_provider (
    provider_key INTEGER AUTOINCREMENT,
    provider_id STRING,
    provider_name STRING,
    specialty STRING,
    hospital STRING,
    city STRING
);

INSERT INTO dim_provider (
    provider_id,
    provider_name,
    specialty,
    hospital,
    city
)
SELECT DISTINCT
    provider_id,
    provider_name,
    specialty,
    hospital,
    city
FROM cancer_analytics.raw.providers_raw;


-- =====================================
-- 2. ENCOUNTER FACT TABLE
-- =====================================
CREATE OR REPLACE TABLE fact_encounter (
    encounter_fact_key INTEGER AUTOINCREMENT,
    encounter_id STRING,
    patient_key INTEGER,
    provider_key INTEGER,
    visit_date DATE,
    visit_type STRING
);

INSERT INTO fact_encounter (
    encounter_id,
    patient_key,
    provider_key,
    visit_date,
    visit_type
)
SELECT
    e.encounter_id,
    p.patient_key,
    pr.provider_key,
    TO_DATE(e.visit_date),
    e.visit_type
FROM cancer_analytics.raw.encounters_raw e
JOIN cancer_analytics.dw.dim_patient p
    ON e.patient_id = p.patient_id
JOIN cancer_analytics.dw.dim_provider pr
    ON e.provider_id = pr.provider_id;


-- =====================================
-- 3. BILLING FACT TABLE
-- =====================================
CREATE OR REPLACE TABLE fact_billing (
    billing_fact_key INTEGER AUTOINCREMENT,
    bill_id STRING,
    encounter_id STRING,
    insurance_provider STRING,
    billed_amount NUMBER(18,2),
    paid_amount NUMBER(18,2)
);

INSERT INTO fact_billing (
    bill_id,
    encounter_id,
    insurance_provider,
    billed_amount,
    paid_amount
)
SELECT
    bill_id,
    encounter_id,
    insurance_provider,
    billed_amount,
    paid_amount
FROM cancer_analytics.raw.billing_raw;


-- =====================================
-- 4. TREATMENT FACT TABLE
-- =====================================
CREATE OR REPLACE TABLE fact_treatment_detail (
    treatment_fact_key INTEGER AUTOINCREMENT,
    treatment_id STRING,
    encounter_id STRING,
    cancer_type STRING,
    treatment_type STRING,
    treatment_cost NUMBER(18,2)
);

INSERT INTO fact_treatment_detail (
    treatment_id,
    encounter_id,
    cancer_type,
    treatment_type,
    treatment_cost
)
SELECT
    treatment_id,
    encounter_id,
    cancer_type,
    treatment_type,
    treatment_cost
FROM cancer_analytics.raw.treatments_raw;
