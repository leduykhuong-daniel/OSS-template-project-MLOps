# Configuration (`config/`)

## Vai trò

Thư mục này chứa tất cả các file cấu hình cho dự án, bao gồm model catalog, training configs, serving configs, và monitoring configs.

## Cấu trúc

```
config/
├── model_catalog.yaml          # ⭐ Model catalog - Quản lý tất cả models
├── training_config.yaml        # Legacy training config
├── serving_config.yaml         # Serving configuration
├── monitoring_config.yaml      # Monitoring configuration
└── models/                     # Per-model configurations
    ├── credit_scoring_config.yaml
    ├── fraud_detection_config.yaml
    └── ...
```

## Files

### `model_catalog.yaml` ⭐
- **Chức năng**: Model catalog - Quản lý tập trung tất cả models
- **Nội dung**:
  - Model definitions với metadata
  - Dependencies giữa models
  - Workflow definitions
  - Registry settings
- **Usage**: Được sử dụng bởi `ModelRegistry` để quản lý models

### `training_config.yaml`
- **Chức năng**: Legacy training configuration (single model)
- **Nội dung**:
  - Data paths
  - Model parameters
  - Training parameters
  - MLflow settings
- **Note**: Vẫn được support cho backward compatibility

### `serving_config.yaml`
- **Chức năng**: API serving configuration
- **Nội dung**:
  - Model paths
  - API settings (host, port, workers)
  - CORS configuration
  - Logging settings

### `monitoring_config.yaml`
- **Chức năng**: Monitoring và alerting configuration
- **Nội dung**:
  - Prometheus settings
  - Model monitoring config
  - Service monitoring config
  - Alerting rules

### `models/*_config.yaml`
- **Chức năng**: Per-model configurations
- **Nội dung** cho mỗi model:
  - Model metadata
  - Data paths
  - Model parameters
  - Training parameters
  - Preprocessing settings
  - MLflow settings
  - Output paths
  - Evaluation metrics

## Guidelines

### 1. Model Catalog Management

**Thêm model mới**:
```yaml
models:
  new_model:
    name: "New Model"
    description: "Model description"
    stage: "underwriting"
    stage_order: 11
    model_type: "classification"
    status: "development"
    version: "v1.0.0"
    config_path: "config/models/new_model_config.yaml"
    training_data_path: "data/processed/new_model/train.csv"
    mlflow_experiment: "new_model_experiment"
    mlflow_model_name: "new_model"
    endpoints:
      - "/api/v1/models/new_model/predict"
    dependencies: []
```

**Update model status**:
```yaml
new_model:
  status: "production"  # development -> staging -> production
```

### 2. Per-Model Config

**Cấu trúc chuẩn**:
```yaml
# Model metadata
model:
  model_id: "model_name"
  name: "Model Name"
  type: "classification"  # classification, regression, clustering
  version: "v1.0.0"

# Data paths
data:
  raw_data_path: "data/raw/model_name"
  processed_data_path: "data/processed/model_name"
  train_data_path: "data/processed/model_name/train.csv"
  test_data_path: "data/processed/model_name/test.csv"
  target_column: "target"

# Model configuration
model_config:
  type: "random_forest"
  parameters:
    n_estimators: 100
    max_depth: 10
    random_state: 42

# Training parameters
training:
  test_size: 0.2
  validation_split: 0.1
  random_state: 42
  cv_folds: 5

# Preprocessing
preprocessing:
  categorical_columns: []
  numerical_columns: []

# MLflow configuration
mlflow:
  tracking_uri: "sqlite:///mlruns/mlflow.db"
  experiment_name: "model_experiment"
  registered_model_name: "model_name"

# Output paths
output:
  model_path: "models/model_name/v1.0.0/model.pkl"
  preprocessor_path: "models/model_name/v1.0.0/preprocessor.pkl"
  metrics_path: "models/model_name/v1.0.0/metrics.json"
```

### 3. Environment Variables

Sử dụng environment variables cho sensitive data:
```yaml
api:
  api_key: "${API_KEY}"  # Will be replaced from environment
```

### 4. Best Practices

- **Version Control**: Commit configs vào git (trừ secrets)
- **Validation**: Validate configs trước khi sử dụng
- **Documentation**: Comment các parameters quan trọng
- **Consistency**: Giữ format nhất quán giữa các configs
- **Defaults**: Provide sensible defaults

### 5. Security

- **Never commit secrets**: Sử dụng environment variables
- **Use .env files**: Cho local development (đã gitignored)
- **Validate inputs**: Check config values trước khi dùng
- **Access control**: Restrict access đến production configs

## Configuration Loading

```python
from src.common.config import load_config

# Load model catalog
from src.common.model_registry import ModelRegistry
registry = ModelRegistry()  # Loads model_catalog.yaml

# Load per-model config
config = load_config("config/models/credit_scoring_config.yaml")

# Load serving config
serving_config = load_config("config/serving_config.yaml")
```

## Testing Configs

- Validate YAML syntax
- Check required fields
- Verify paths exist
- Test environment variable substitution

## Dependencies

- `pyyaml`: YAML parsing
- `python-dotenv`: Environment variables
- `src.common.config`: Config loading utilities

