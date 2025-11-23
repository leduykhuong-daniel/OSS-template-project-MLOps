# Airflow (`airflow/`)

## Vai trò

Thư mục này chứa Apache Airflow DAGs để orchestrate training workflows, evaluation pipelines, và các automated tasks trong MLOps pipeline.

## Cấu trúc

```
airflow/
├── dags/                    # Airflow DAGs
│   ├── training_dag.py     # Legacy single-model training DAG
│   ├── multi_model_training_dag.py  # Multi-model training DAGs
│   └── evaluation_dag.py   # Model evaluation DAG
└── requirements.txt         # Airflow dependencies
```

## DAGs

### `training_dag.py`
- **Chức năng**: Legacy single-model training workflow
- **Tasks**:
  1. Prepare data
  2. Train model
  3. Evaluate model
  4. Register model to MLflow
- **Schedule**: Daily
- **Note**: Vẫn được support cho backward compatibility

### `multi_model_training_dag.py`
- **Chức năng**: Multi-model training DAGs
- **Features**:
  - Tự động tạo DAG cho mỗi production model
  - Workflow DAGs với dependencies
  - Per-model scheduling
- **DAGs Generated**:
  - `train_{model_id}`: DAG cho từng model
  - `credit_approval_workflow_training`: Workflow DAG

### `evaluation_dag.py`
- **Chức năng**: Model evaluation và drift detection
- **Tasks**:
  1. Evaluate model performance
  2. Check for model drift
- **Schedule**: Every 6 hours

## Guidelines

### 1. DAG Development

**DAG Structure**:
```python
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'mlops',
    'depends_on_past': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

dag = DAG(
    'dag_name',
    default_args=default_args,
    description='DAG description',
    schedule_interval=timedelta(days=1),
    start_date=datetime(2024, 1, 1),
    catchup=False,
)

# Define tasks
task1 = PythonOperator(
    task_id='task1',
    python_callable=function,
    dag=dag,
)

# Define dependencies
task1 >> task2
```

### 2. Task Dependencies

**Sequential**:
```python
task1 >> task2 >> task3
```

**Parallel**:
```python
[task1, task2] >> task3
```

**Complex**:
```python
task1 >> [task2, task3] >> task4
```

### 3. Error Handling

**Retries**:
```python
default_args = {
    'retries': 3,
    'retry_delay': timedelta(minutes=5),
}
```

**On Failure**:
```python
def on_failure_callback(context):
    # Send alert, log error, etc.
    pass

dag = DAG(
    'dag_name',
    on_failure_callback=on_failure_callback,
)
```

### 4. Scheduling

**Common Schedules**:
- `timedelta(days=1)`: Daily
- `timedelta(hours=6)`: Every 6 hours
- `timedelta(minutes=30)`: Every 30 minutes
- `"0 0 * * *"`: Cron expression (daily at midnight)

### 5. Best Practices

**Idempotency**:
- Tasks should be idempotent
- Can be rerun safely
- Check if work already done

**Resource Management**:
- Set appropriate resource limits
- Use pools để limit concurrent tasks
- Monitor resource usage

**Logging**:
- Log important steps
- Include context trong logs
- Use Airflow's logging system

## Deployment

### Local Development
```bash
# Start Airflow
airflow webserver
airflow scheduler

# Access UI
# http://localhost:8080
```

### Production
- Deploy với Docker/Kubernetes
- Use external database (PostgreSQL)
- Setup authentication
- Configure monitoring

## Monitoring

- **Airflow UI**: Monitor DAG runs
- **Logs**: View task logs
- **Metrics**: Track DAG performance
- **Alerts**: Setup alerts cho failures

## Dependencies

- **apache-airflow**: Airflow core
- **apache-airflow-providers-***: Providers cho integrations
- Project modules: Import từ `src/`

## Troubleshooting

### DAGs not appearing
- Check DAG files trong `dags/` folder
- Verify Python syntax
- Check Airflow logs
- Restart scheduler

### Task failures
- Check task logs
- Verify dependencies
- Check resource availability
- Review error messages

### Performance issues
- Optimize task execution
- Use appropriate resources
- Check database performance
- Monitor system resources

