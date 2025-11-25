from airflow import DAG
from datetime import datetime
from airflow.operators.python import PythonOperator
from scripts.youtube_api_extractor import extract_youtube_data
from scripts.s3_upload_helper import upload_to_s3

default_args = {
    "owner": "airflow",
    "start_date": datetime(2025, 1, 1),
}

with DAG(
    "youtube_data_pipeline",
    default_args=default_args,
    schedule_interval="@daily",
    catchup=False
) as dag:

    extract = PythonOperator(
        task_id="extract_youtube_api",
        python_callable=extract_youtube_data
    )

    upload = PythonOperator(
        task_id="upload_to_s3",
        python_callable=upload_to_s3
    )

    extract >> upload
