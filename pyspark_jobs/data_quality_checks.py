import os
import sys
from pathlib import Path
import pandas as pd
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when

# -----------------------------
# Environment settings
# -----------------------------
os.environ["JAVA_HOME"] = r"C:\Program Files\Java\jdk-17"
os.environ["SPARK_LOCAL_HOSTNAME"] = "localhost"
os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

# -----------------------------
# Project paths
# -----------------------------
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
REJECTED_DIR = BASE_DIR / "rejected_data"
AUDIT_DIR = BASE_DIR / "audit_logs"
WAREHOUSE_DIR = str((BASE_DIR / "spark_warehouse").resolve()).replace("\\", "/")

REJECTED_DIR.mkdir(exist_ok=True)
AUDIT_DIR.mkdir(exist_ok=True)

# -----------------------------
# Spark session
# -----------------------------
spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("Cancer Data Quality Checks")
    .config("spark.sql.warehouse.dir", WAREHOUSE_DIR)
    .config("spark.hadoop.fs.defaultFS", "file:///")
    .config("spark.hadoop.fs.file.impl", "org.apache.hadoop.fs.LocalFileSystem")
    .config("spark.hadoop.fs.AbstractFileSystem.file.impl", "org.apache.hadoop.fs.local.LocalFs")
    .config("spark.ui.enabled", "false")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")

# -----------------------------
# Read patients dataset
# -----------------------------
patients_path = str((DATA_DIR / "Global Cancer Patients.csv").resolve()).replace("\\", "/")

patients_df = (
    spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv(patients_path)
)

# -----------------------------
# Data quality checks
# -----------------------------
patients_checked_df = patients_df.withColumn(
    "dq_status",
    when(col("Patient_ID").isNull(), "REJECTED")
    .when(col("Cancer_Type").isNull(), "REJECTED")
    .when(col("Cancer_Stage").isNull(), "REJECTED")
    .when(col("Age") <= 0, "REJECTED")
    .otherwise("VALID")
)

# -----------------------------
# Split valid and rejected
# -----------------------------
valid_df = patients_checked_df.filter(col("dq_status") == "VALID")
rejected_df = patients_checked_df.filter(col("dq_status") == "REJECTED")

valid_count = valid_df.count()
rejected_count = rejected_df.count()

# -----------------------------
# Show valid records
# -----------------------------
print("\nVALID RECORDS")
valid_df.show(5, truncate=False)
print("Valid row count:", valid_count)

# -----------------------------
# Show rejected records
# -----------------------------
print("\nREJECTED RECORDS")
rejected_df.show(5, truncate=False)
print("Rejected row count:", rejected_count)

# -----------------------------
# Save rejected records
# -----------------------------
rejected_output_path = REJECTED_DIR / "patients_rejected.csv"

if rejected_count > 0:
    rejected_pd = rejected_df.toPandas()
    rejected_pd.to_csv(rejected_output_path, index=False)
else:
    pd.DataFrame(columns=patients_checked_df.columns).to_csv(rejected_output_path, index=False)

# -----------------------------
# Save audit log
# -----------------------------
audit_output_path = AUDIT_DIR / "patients_audit_log.csv"

audit_pd = pd.DataFrame([
    {
        "dataset_name": "patients_dataset",
        "valid_rows": valid_count,
        "rejected_rows": rejected_count
    }
])

audit_pd.to_csv(audit_output_path, index=False)

# -----------------------------
# Print audit log
# -----------------------------
print("\nAUDIT LOG")
print(f"{'dataset_name':<20} {'valid_rows':<12} {'rejected_rows':<15}")
print(f"{'patients_dataset':<20} {valid_count:<12} {rejected_count:<15}")

spark.stop()