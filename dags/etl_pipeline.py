from airflow import DAG
from airflow.providers.snowflake.operators.snowflake import SnowflakeOperator
from airflow.providers.amazon.aws.operators.glue import GlueJobOperator
from datetime import datetime

with DAG(
    dag_id="data_migration_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False
) as dag:

    # Step 1: Extract from Snowflake
    extract = SnowflakeOperator(
        task_id="extract_data",
        sql="sql/unload.sql"
    )

    # Step 2: Transform using Glue
    transform = GlueJobOperator(
        task_id="transform_data",
        job_name="etl-job"
    )

    # Step 3: Load into Snowflake
    load = SnowflakeOperator(
        task_id="load_data",
        sql="sql/merge.sql"
    )

    extract >> transform >> load