import os

print("Starting Bronze Pipeline...")

print("Step 1: Running Bronze ingestion for all datasets")
os.system("python pyspark_jobs/bronze_all_datasets.py")

print("Step 2: Running data quality checks")
os.system("python pyspark_jobs/data_quality_checks.py")

print("Bronze Pipeline completed successfully.")