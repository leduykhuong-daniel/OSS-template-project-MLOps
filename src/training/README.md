# Training Module (`src/training/`)

## Vai trò

Module này chứa tất cả code liên quan đến training và đánh giá machine learning models, hỗ trợ cả single-model và multi-model training.

## Files

### `data_loader.py`
- **Chức năng**: Load và split data từ các định dạng khác nhau
- **Classes/Functions**:
  - `load_data()`: Load data từ CSV, Parquet, Pickle
  - `split_data()`: Split data thành train/test sets
- **Usage**: Được sử dụng trong training pipeline

### `preprocessor.py`
- **Chức năng**: Data preprocessing và feature engineering
- **Classes**:
  - `DataPreprocessor`: Preprocessing pipeline với scaling và encoding
- **Features**:
  - Categorical encoding
  - Numerical scaling
  - Save/load preprocessor

### `trainer.py`
- **Chức năng**: Model training logic
- **Classes**:
  - `ModelTrainer`: Trainer cho single model
- **Features**:
  - MLflow integration
  - Model saving
  - Training metrics logging

### `evaluator.py`
- **Chức năng**: Model evaluation và metrics calculation
- **Functions**:
  - `evaluate_model()`: Tính toán metrics
  - `print_evaluation_report()`: In báo cáo evaluation
- **Metrics**: Accuracy, Precision, Recall, F1, ROC AUC, etc.

### `multi_model_trainer.py`
- **Chức năng**: Multi-model training support
- **Classes**:
  - `MultiModelTrainer`: Trainer cho nhiều models
- **Features**:
  - Train từng model riêng
  - Train theo stage
  - Train theo workflow
  - Tự động load config từ catalog

## Guidelines

### 1. Training Workflow
```python
# 1. Load data
df = load_data("data/processed/train.csv")

# 2. Split data
X_train, X_test, y_train, y_test = split_data(df, target_column)

# 3. Preprocess
preprocessor = DataPreprocessor()
X_train_processed = preprocessor.fit_transform(X_train)
X_test_processed = preprocessor.transform(X_test)

# 4. Train
trainer = ModelTrainer(model_type="random_forest")
trainer.train(X_train_processed, y_train, X_test_processed, y_test)

# 5. Evaluate
metrics = evaluate_model(trainer.model, X_test_processed, y_test)

# 6. Save
trainer.save_model("models/model.pkl")
preprocessor.save("models/preprocessor.pkl")
```

### 2. Multi-Model Training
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

### 3. MLflow Integration
- Tất cả training đều log vào MLflow
- Track parameters, metrics, và artifacts
- Model registry integration

### 4. Error Handling
- Validate data trước khi training
- Handle missing values
- Check data types
- Validate model parameters

### 5. Best Practices
- Luôn sử dụng random_state cho reproducibility
- Log tất cả hyperparameters
- Save preprocessor cùng với model
- Validate model performance trước khi save

## Testing

Tests nằm trong `tests/unit/` và `tests/integration/`:
- Unit tests cho từng function
- Integration tests cho training pipeline
- Mock data cho testing

## Dependencies

- `pandas`, `numpy`: Data manipulation
- `scikit-learn`: ML algorithms và metrics
- `mlflow`: Model tracking
- `joblib`: Model serialization

