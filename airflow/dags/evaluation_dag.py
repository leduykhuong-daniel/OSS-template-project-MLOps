"""Airflow DAG for model evaluation workflow."""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    'owner': 'mlops',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

dag = DAG(
    'mlops_evaluation_pipeline',
    default_args=default_args,
    description='MLOps model evaluation pipeline',
    schedule_interval=timedelta(hours=6),  # Run every 6 hours
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['mlops', 'evaluation'],
)

# Task: Evaluate model performance
evaluate_model = BashOperator(
    task_id='evaluate_model',
    bash_command='python -m src.training.evaluator --config config/training_config.yaml',
    dag=dag,
)

# Task: Check for model drift
check_drift = BashOperator(
    task_id='check_drift',
    bash_command='python -m src.monitoring.drift_detector --config config/monitoring_config.yaml',
    dag=dag,
)

# Define task dependencies
evaluate_model >> check_drift

