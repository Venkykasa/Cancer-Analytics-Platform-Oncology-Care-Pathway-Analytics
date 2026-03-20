import os
from pathlib import Path
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# Java / Spark settings
os.environ["JAVA_HOME"] = r"C:\Program Files\Java\jdk-17"
os.environ["SPARK_LOCAL_HOSTNAME"] = "localhost"

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("Cancer Bronze All Datasets")
    .config("spark.sql.warehouse.dir", str((BASE_DIR / "spark_warehouse").resolve()).replace("\\", "/"))
    .config("spark.hadoop.fs.defaultFS", "file:///")
    .config("spark.hadoop.fs.file.impl", "org.apache.hadoop.fs.LocalFileSystem")
    .config("spark.hadoop.fs.AbstractFileSystem.file.impl", "org.apache.hadoop.fs.local.LocalFs")
    .config("spark.ui.enabled", "false")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")

# -----------------------------
# 1. PATIENTS
# -----------------------------
patients_path = str((DATA_DIR / "Global Cancer Patients.csv").resolve()).replace("\\", "/")

patients_df = (
    spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv(patients_path)
)

patients_clean_df = patients_df.dropna(subset=["Patient_ID", "Cancer_Type", "Cancer_Stage"])
patients_clean_df = patients_clean_df.filter(col("Age") > 0)

print("\nPATIENTS DATA")
patients_clean_df.show(5, truncate=False)
print("Patients row count:", patients_clean_df.count())

# -----------------------------
# 2. PROVIDERS
# -----------------------------
providers_path = str((DATA_DIR / "providers.csv").resolve()).replace("\\", "/")

providers_df = (
    spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv(providers_path)
)

providers_clean_df = providers_df.dropna(subset=["provider_id", "provider_name", "specialty"])

print("\nPROVIDERS DATA")
providers_clean_df.show(5, truncate=False)
print("Providers row count:", providers_clean_df.count())

# -----------------------------
# 3. ENCOUNTERS
# -----------------------------
encounters_path = str((DATA_DIR / "encounters.csv").resolve()).replace("\\", "/")

encounters_df = (
    spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv(encounters_path)
)

encounters_clean_df = encounters_df.dropna(subset=["encounter_id", "patient_id", "provider_id", "visit_date"])

print("\nENCOUNTERS DATA")
encounters_clean_df.show(5, truncate=False)
print("Encounters row count:", encounters_clean_df.count())

# -----------------------------
# 4. TREATMENTS
# -----------------------------
treatments_path = str((DATA_DIR / "treatments.csv").resolve()).replace("\\", "/")

treatments_df = (
    spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv(treatments_path)
)

treatments_clean_df = treatments_df.dropna(subset=["treatment_id", "encounter_id", "treatment_type", "treatment_cost"])
treatments_clean_df = treatments_clean_df.filter(col("treatment_cost") > 0)

print("\nTREATMENTS DATA")
treatments_clean_df.show(5, truncate=False)
print("Treatments row count:", treatments_clean_df.count())

# -----------------------------
# 5. BILLING
# -----------------------------
billing_path = str((DATA_DIR / "billing.csv").resolve()).replace("\\", "/")

billing_df = (
    spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv(billing_path)
)

billing_clean_df = billing_df.dropna(subset=["bill_id", "encounter_id", "billed_amount", "paid_amount"])
billing_clean_df = billing_clean_df.filter((col("billed_amount") > 0) & (col("paid_amount") >= 0))

print("\nBILLING DATA")
billing_clean_df.show(5, truncate=False)
print("Billing row count:", billing_clean_df.count())

spark.stop()