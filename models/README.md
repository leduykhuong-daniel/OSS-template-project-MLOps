# Models Directory (`models/`)

## Vai trò

Thư mục này chứa tất cả model artifacts (trained models, preprocessors, metrics) được tổ chức theo model ID và version. **Lưu ý**: Model files được gitignored và quản lý bằng MLflow.

## Cấu trúc

```
models/
├── credit_scoring/
│   └── v1.0.0/
│       ├── model.pkl
│       ├── preprocessor.pkl
│       ├── metrics.json
│       └── feature_importance.json
├── fraud_detection/
│   └── v1.0.0/
│       └── ...
└── ...
```

## Organization

### By Model ID
- Mỗi model có thư mục riêng: `models/{model_id}/`
- Tên thư mục phải match với `model_id` trong catalog

### By Version
- Mỗi version có thư mục riêng: `models/{model_id}/{version}/`
- Version format: `v1.0.0`, `v1.1.0`, `v2.0.0` (semantic versioning)
- Support multiple versions cùng lúc

### Model Artifacts
Mỗi version chứa:
- `model.pkl`: Trained model (joblib format)
- `preprocessor.pkl`: Preprocessing pipeline
- `metrics.json`: Evaluation metrics
- `feature_importance.json`: Feature importance (nếu có)
- `cluster_centers.json`: Cluster centers (cho clustering models)

## Guidelines

### 1. Model Versioning

**Semantic Versioning**:
- `v1.0.0`: Initial release
- `v1.1.0`: Minor update (new features, same API)
- `v2.0.0`: Major update (breaking changes)

**Version Management**:
```python
from src.common.model_registry import ModelRegistry

registry = ModelRegistry()
model_path = registry.get_model_path("credit_scoring", version="v1.0.0")
```

### 2. Model Storage

**Local Storage**:
- Models được lưu trong `models/{model_id}/{version}/`
- Use joblib cho serialization
- Compress nếu cần

**MLflow Integration**:
```python
import mlflow

# Log model
mlflow.sklearn.log_model(model, "model")

# Register model
mlflow.register_model("runs:/run_id/model", "model_name")
```

**Remote Storage** (Production):
- Store models trong S3, GCS, hoặc MLflow artifact store
- Use MLflow model registry
- Backup models regularly

### 3. Model Artifacts

**Required Files**:
- `model.pkl`: Trained model (required)
- `preprocessor.pkl`: Preprocessor (required)
- `metrics.json`: Evaluation metrics (recommended)

**Optional Files**:
- `feature_importance.json`: Feature importance
- `config.json`: Model configuration
- `metadata.json`: Model metadata

### 4. Model Loading

**In Training**:
```python
from src.training.trainer import ModelTrainer

trainer = ModelTrainer()
trainer.save_model("models/credit_scoring/v1.0.0/model.pkl")
```

**In Serving**:
```python
from src.serving.predictor import ModelPredictor

predictor = ModelPredictor("models/credit_scoring/v1.0.0/model.pkl")
```

**Multi-Model**:
```python
from src.serving.multi_model_router import MultiModelRouter

router = MultiModelRouter()
router.load_model("credit_scoring")
```

### 5. Model Lifecycle

**Development**:
- Train và save models locally
- Test models trước khi promote
- Document model performance

**Staging**:
- Deploy to staging environment
- Validate với production-like data
- Monitor performance

**Production**:
- Deploy to production
- Monitor continuously
- Plan for updates

**Archived**:
- Keep old versions for rollback
- Document why archived
- Clean up old versions periodically

### 6. Model Metadata

Mỗi model nên có metadata:
- Model ID và version
- Training date
- Training data version
- Performance metrics
- Dependencies
- Author

**Example**: `models/credit_scoring/v1.0.0/metadata.json`
```json
{
  "model_id": "credit_scoring",
  "version": "v1.0.0",
  "trained_date": "2024-01-15",
  "training_data_version": "v1.0.0",
  "metrics": {
    "accuracy": 0.85,
    "roc_auc": 0.92
  },
  "dependencies": [],
  "author": "ML Team"
}
```

## Best Practices

### 1. Model Naming
- Use descriptive model IDs
- Follow naming conventions
- Document model purpose

### 2. Version Control
- Always version models
- Keep version history
- Document changes between versions

### 3. Model Validation
- Validate model performance trước khi save
- Check model compatibility
- Verify preprocessing pipeline

### 4. Model Security
- Protect model files
- Control access
- Encrypt sensitive models

### 5. Model Documentation
- Document model purpose
- Record training parameters
- Track performance metrics
- Note limitations

## Dependencies

- **joblib**: Model serialization
- **MLflow**: Model tracking và registry
- **src.common.model_registry**: Model path management
- **src.serving.predictor**: Model loading

## Troubleshooting

### Model not found
- Check model path trong config
- Verify model version
- Check MLflow registry

### Model loading errors
- Verify model format
- Check dependencies
- Validate preprocessing pipeline

### Version conflicts
- Use explicit versions
- Check model compatibility
- Update catalog nếu cần

