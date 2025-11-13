"""Airflow DAG for model training workflow."""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator

default_args = {
    'owner': 'mlops',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

dag = DAG(
    'mlops_training_pipeline',
    default_args=default_args,
    description='MLOps training pipeline',
    schedule_interval=timedelta(days=1),  # Run daily
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['mlops', 'training'],
)

# Task 1: Data preparation
prepare_data = BashOperator(
    task_id='prepare_data',
    bash_command='python -m src.training.data_loader --config config/training_config.yaml',
    dag=dag,
)

# Task 2: Model training
train_model = BashOperator(
    task_id='train_model',
    bash_command='python -m src.training.trainer --config config/training_config.yaml',
    dag=dag,
)

# Task 3: Model evaluation
evaluate_model = BashOperator(
    task_id='evaluate_model',
    bash_command='python -m src.training.evaluator --config config/training_config.yaml',
    dag=dag,
)

# Task 4: Register model to MLflow
register_model = BashOperator(
    task_id='register_model',
    bash_command='mlflow models register --model-uri runs:/latest/model --name mlops_model',
    dag=dag,
)

# Define task dependencies
prepare_data >> train_model >> evaluate_model >> register_model

