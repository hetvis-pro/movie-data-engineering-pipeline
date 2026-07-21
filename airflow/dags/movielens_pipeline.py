from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime


with DAG(
    dag_id="movielens_pipeline",
    start_date=datetime(2026, 7, 20),
    schedule="@daily",
    catchup=False,
) as dag:


    start_task = BashOperator(
        task_id="start_pipeline",
        bash_command="echo 'MovieLens pipeline started!'"
    )


    end_task = BashOperator(
        task_id="end_pipeline",
        bash_command="echo 'MovieLens pipeline completed!'"
    )


    start_task >> end_task