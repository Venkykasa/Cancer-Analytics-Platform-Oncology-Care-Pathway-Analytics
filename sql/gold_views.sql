USE DATABASE cancer_analytics;
USE SCHEMA semantic;

-- =====================================
-- 1. PROVIDER PERFORMANCE VIEW
-- =====================================
CREATE OR REPLACE VIEW vw_provider_performance AS
SELECT
    p.provider_name,
    p.specialty,
    p.hospital,
    COUNT(f.encounter_id) AS total_encounters
FROM cancer_analytics.dw.fact_encounter f
JOIN cancer_analytics.dw.dim_provider p
    ON f.provider_key = p.provider_key
GROUP BY
    p.provider_name,
    p.specialty,
    p.hospital;


-- =====================================
-- 2. BILLING TRENDS VIEW
-- =====================================
CREATE OR REPLACE VIEW vw_billing_trends AS
SELECT
    insurance_provider,
    SUM(billed_amount) AS total_billed_amount,
    SUM(paid_amount) AS total_paid_amount
FROM cancer_analytics.dw.fact_billing
GROUP BY insurance_provider;


-- =====================================
-- 3. TREATMENT ANALYSIS VIEW
-- =====================================
CREATE OR REPLACE VIEW vw_treatment_analysis AS
SELECT
    cancer_type,
    treatment_type,
    COUNT(*) AS treatment_count,
    AVG(treatment_cost) AS avg_treatment_cost
FROM cancer_analytics.dw.fact_treatment_detail
GROUP BY
    cancer_type,
    treatment_type;


-- =====================================
-- 4. ENCOUNTER VOLUME VIEW
-- =====================================
CREATE OR REPLACE VIEW vw_encounter_volume AS
SELECT
    visit_type,
    COUNT(*) AS total_visits
FROM cancer_analytics.dw.fact_encounter
GROUP BY visit_type;