from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from etl.pipeline import extract, transform, load

with DAG('prod_pipeline', start_date=datetime(2024,1,1), schedule_interval='@daily', catchup=False) as dag:

    extract_task = PythonOperator(task_id='extract', python_callable=extract)
    transform_task = PythonOperator(task_id='transform', python_callable=lambda: transform(extract()))
    load_task = PythonOperator(task_id='load', python_callable=lambda: load(transform(extract())))

    extract_task >> transform_task >> load_task
