from datetime import datetime
import airflow
from airflow.operators.bash import BashOperator # type: ignore

with airflow.DAG(
    dag_id="oncology_pipeline_dag",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["oncology", "medallion", "snowflake", "pyspark"]
) as dag:

    bronze_ingestion_task = BashOperator(
        task_id="bronze_ingestion_task",
        bash_command="python D:/cancer_analytics_platform/pyspark_jobs/bronze_all_datasets.py"
    )

    data_quality_task = BashOperator(
        task_id="data_quality_task",
        bash_command="python D:/cancer_analytics_platform/pyspark_jobs/data_quality_checks.py"
    )

    silver_transformation_task = BashOperator(
        task_id="silver_transformation_task",
        bash_command='echo "Run Snowflake Silver layer SQL transformations here"'
    )

    gold_view_refresh_task = BashOperator(
        task_id="gold_view_refresh_task",
        bash_command='echo "Refresh Snowflake Gold views here"'
    )

    bronze_ingestion_task >> data_quality_task >> silver_transformation_task >> gold_view_refresh_task