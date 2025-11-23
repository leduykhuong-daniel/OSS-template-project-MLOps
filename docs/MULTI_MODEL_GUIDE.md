# Hướng dẫn Quản lý Multi-Model trong MLOps Template

## Tổng quan

Template này đã được cải tiến để hỗ trợ quản lý nhiều ML models trong một dự án, đặc biệt phù hợp cho quy trình bảo hiểm số end-to-end với 10 models ở các giai đoạn khác nhau.

## Kiến trúc Multi-Model

### 1. Model Catalog

File `config/model_catalog.yaml` là trung tâm quản lý tất cả các models trong dự án:

```yaml
models:
  risk_assessment:
    name: "Risk Assessment Model"
    stage: "underwriting"
    stage_order: 1
    model_type: "classification"
    status: "production"
    version: "v1.0.0"
    config_path: "config/models/risk_assessment_config.yaml"
    dependencies: []
```

### 2. Cấu trúc thư mục

```
models/
├── risk_assessment/
│   └── v1.0.0/
│       ├── model.pkl
│       ├── preprocessor.pkl
│       └── metrics.json
├── fraud_detection/
│   └── v1.0.0/
│       └── ...
└── ...

config/
├── model_catalog.yaml          # Catalog chính
└── models/
    ├── risk_assessment_config.yaml
    ├── fraud_detection_config.yaml
    └── ...
```

### 3. Model Registry

`ModelRegistry` class quản lý lifecycle của tất cả models:

```python
from src.common.model_registry import ModelRegistry

registry = ModelRegistry()

# Lấy thông tin model
model = registry.get_model("credit_scoring")

# List models theo stage
models = registry.get_models_by_stage("underwriting")

# List production models
production_models = registry.get_production_models()
```

## Sử dụng

### Training một model

```bash
# Training một model cụ thể
./scripts/train_model.sh risk_assessment

# Training tất cả models trong một stage
./scripts/train_stage.sh underwriting
```

### Training bằng Python

```python
from src.training.multi_model_trainer import MultiModelTrainer

trainer = MultiModelTrainer()

# Train một model
metrics = trainer.train_model("credit_scoring")

# Train tất cả models trong stage
results = trainer.train_models_by_stage("underwriting")

# Train workflow models
results = trainer.train_workflow_models("credit_approval_workflow")
```

### Serving Multi-Model API

API đã được cải tiến để hỗ trợ nhiều models:

```python
# List tất cả models
GET /api/v1/models

# Lấy thông tin một model
GET /api/v1/models/{model_id}

# Predict với một model
POST /api/v1/models/risk_assessment/predict
{
    "features": [1.0, 2.0, 3.0, ...]
}

# Predict với workflow end-to-end
POST /api/v1/workflows/insurance_underwriting_workflow/predict
{
    "features": [1.0, 2.0, 3.0, ...]
}
```

### Workflow End-to-End

Template hỗ trợ định nghĩa workflows để chạy nhiều models theo thứ tự:

```yaml
workflows:
  insurance_underwriting_workflow:
    name: "Insurance Underwriting Workflow"
    stages:
      - stage: "underwriting"
        models:
          - risk_assessment
          - fraud_detection
        order: "parallel"
      - stage: "pricing"
        models:
          - premium_calculation
        order: "sequential"
```

## Quản lý Model Lifecycle

### Model Status

- `development`: Model đang phát triển
- `staging`: Model đang test
- `production`: Model đang production
- `archived`: Model đã ngừng sử dụng

### Model Dependencies

Models có thể phụ thuộc vào nhau:

```yaml
premium_calculation:
  dependencies: ["risk_assessment"]
```

Khi training, dependencies sẽ được xử lý tự động.

### Model Versioning

Mỗi model có version riêng:

```yaml
risk_assessment:
  version: "v1.0.0"
```

Models được lưu theo cấu trúc: `models/{model_id}/{version}/`

## Monitoring Multi-Model

### Per-Model Monitoring

Mỗi model có thể được monitor riêng:

- Model performance metrics
- Prediction latency
- Error rates
- Data drift detection

### Workflow Monitoring

Monitor toàn bộ workflow:

- End-to-end latency
- Success rate
- Model dependencies performance

## Best Practices

### 1. Tổ chức Models theo Stage

Nhóm models theo giai đoạn trong quy trình:

- `underwriting`: Risk assessment, fraud detection
- `pricing`: Premium calculation
- `risk_management`: Claim prediction
- `claims_processing`: Claim validation, claim amount estimation
- `marketing`: Customer segmentation
- `retention`: Churn prediction
- `sales`: Product recommendation
- `analytics`: Customer lifetime value

### 2. Quản lý Dependencies

Định nghĩa rõ dependencies giữa các models để đảm bảo thứ tự training và serving đúng.

### 3. Version Control

- Sử dụng semantic versioning (v1.0.0, v1.1.0, v2.0.0)
- Track changes trong MLflow
- Document breaking changes

### 4. Testing

Test từng model riêng và test workflow end-to-end:

```python
# Unit test cho từng model
pytest tests/unit/test_risk_assessment.py

# Integration test cho workflow
pytest tests/integration/test_insurance_underwriting_workflow.py
```

### 5. Deployment Strategy

- Deploy từng model độc lập
- A/B testing cho model mới
- Gradual rollout
- Rollback plan

## Ví dụ: Insurance Digital Workflow

Quy trình bảo hiểm số end-to-end với 10 models:

1. **Risk Assessment** (underwriting) - Đánh giá rủi ro
2. **Fraud Detection** (underwriting) - Phát hiện gian lận
3. **Premium Calculation** (pricing) - Tính toán phí bảo hiểm
4. **Claim Prediction** (risk_management) - Dự đoán khả năng claim
5. **Claim Validation** (claims_processing) - Xác thực claim
6. **Claim Amount Estimation** (claims_processing) - Ước tính số tiền claim
7. **Customer Segmentation** (marketing) - Phân khúc khách hàng
8. **Churn Prediction** (retention) - Dự đoán khách hàng rời bỏ
9. **Product Recommendation** (sales) - Đề xuất sản phẩm
10. **Customer Lifetime Value** (analytics) - Giá trị khách hàng trọn đời

Mỗi model có config riêng, có thể train độc lập hoặc theo workflow.

## Troubleshooting

### Model không load được

```python
# Check model path
from src.common.model_registry import ModelRegistry
registry = ModelRegistry()
model_path = registry.get_model_path("risk_assessment")
print(model_path.exists())
```

### Dependencies không đúng

Kiểm tra dependencies trong `model_catalog.yaml`:

```yaml
model_id:
  dependencies: ["dependency_model_1", "dependency_model_2"]
```

### Config không tìm thấy

Đảm bảo `config_path` trong catalog trỏ đúng file config:

```yaml
config_path: "config/models/risk_assessment_config.yaml"
```

