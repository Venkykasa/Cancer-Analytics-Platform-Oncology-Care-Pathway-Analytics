import os
from pathlib import Path
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# Force Java 17 for this script
os.environ["JAVA_HOME"] = r"C:\Program Files\Java\jdk-17"
os.environ["SPARK_LOCAL_HOSTNAME"] = "localhost"

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = str((BASE_DIR / "data" / "Global Cancer Patients.csv").resolve()).replace("\\", "/")
WAREHOUSE_DIR = str((BASE_DIR / "spark_warehouse").resolve()).replace("\\", "/")

# Create Spark session
spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("Cancer Bronze Ingestion")
    .config("spark.sql.warehouse.dir", WAREHOUSE_DIR)
    .config("spark.hadoop.fs.defaultFS", "file:///")
    .config("spark.hadoop.fs.file.impl", "org.apache.hadoop.fs.LocalFileSystem")
    .config("spark.hadoop.fs.AbstractFileSystem.file.impl", "org.apache.hadoop.fs.local.LocalFs")
    .config("spark.ui.enabled", "false")
    .getOrCreate()
)

# Optional: reduce noisy logs
spark.sparkContext.setLogLevel("ERROR")

# Read CSV
patients_df = (
    spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv(DATA_FILE)
)

# Basic validation / cleaning
patients_clean_df = patients_df.dropna(subset=["Patient_ID", "Cancer_Type", "Cancer_Stage"])
patients_clean_df = patients_clean_df.filter(col("Age") > 0)

# Show result
patients_clean_df.show(5, truncate=False)
print("Row count:", patients_clean_df.count())

spark.stop()