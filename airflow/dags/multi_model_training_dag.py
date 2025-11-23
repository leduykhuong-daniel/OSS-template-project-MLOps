"""Airflow DAG for multi-model training workflow."""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.common.model_registry import ModelRegistry
from src.training.multi_model_trainer import MultiModelTrainer

default_args = {
    'owner': 'mlops',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}


def train_model_task(model_id: str):
    """Task function to train a specific model."""
    trainer = MultiModelTrainer()
    try:
        metrics = trainer.train_model(model_id)
        print(f"Model {model_id} trained successfully")
        return metrics
    except Exception as e:
        print(f"Failed to train model {model_id}: {str(e)}")
        raise


def create_model_training_dag(model_id: str, schedule: timedelta = timedelta(days=1)):
    """
    Create a DAG for training a specific model.
    
    Args:
        model_id: Model identifier
        schedule: Schedule interval
    """
    registry = ModelRegistry()
    model = registry.get_model(model_id)
    
    if not model:
        raise ValueError(f"Model not found: {model_id}")
    
    dag_id = f"train_{model_id}"
    
    dag = DAG(
        dag_id,
        default_args=default_args,
        description=f'Training pipeline for {model.name}',
        schedule_interval=schedule,
        start_date=datetime(2024, 1, 1),
        catchup=False,
        tags=['mlops', 'training', model_id, model.stage],
    )
    
    # Training task
    train_task = PythonOperator(
        task_id=f'train_{model_id}',
        python_callable=train_model_task,
        op_args=[model_id],
        dag=dag,
    )
    
    return dag


# Create DAGs for all production models
registry = ModelRegistry()
production_models = registry.get_production_models()

for model in production_models:
    dag_id = f"train_{model.model_id}"
    globals()[dag_id] = create_model_training_dag(model.model_id)


# Create workflow DAG for insurance underwriting
insurance_underwriting_dag = DAG(
    'insurance_underwriting_workflow_training',
    default_args=default_args,
    description='Training pipeline for insurance underwriting workflow',
    schedule_interval=timedelta(days=1),
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['mlops', 'workflow', 'insurance_underwriting'],
)

# Get workflow models
workflow_models = registry.get_workflow_models('insurance_underwriting_workflow')

# Create training tasks for each model in workflow
previous_task = None
for model in workflow_models:
    train_task = PythonOperator(
        task_id=f'train_{model.model_id}',
        python_callable=train_model_task,
        op_args=[model.model_id],
        dag=insurance_underwriting_dag,
    )
    
    if previous_task:
        previous_task >> train_task
    
    previous_task = train_task

