# Notebooks (`notebooks/`)

## Vai trò

Thư mục này chứa Jupyter notebooks cho exploratory data analysis, feature engineering, và model experimentation. Notebooks được sử dụng trong giai đoạn development và research.

## Cấu trúc

```
notebooks/
├── 01_exploratory_data_analysis.ipynb
├── 02_feature_engineering.ipynb
├── 03_model_experimentation.ipynb
└── README.md
```

## Notebooks

### `01_exploratory_data_analysis.ipynb`
- **Mục đích**: Exploratory Data Analysis (EDA)
- **Nội dung**:
  - Data loading và inspection
  - Statistical summaries
  - Data visualization
  - Missing value analysis
  - Outlier detection
  - Feature distributions
- **Output**: Insights về data, visualizations

### `02_feature_engineering.ipynb`
- **Mục đích**: Feature engineering và preprocessing
- **Nội dung**:
  - Feature creation
  - Feature transformation
  - Encoding categorical variables
  - Scaling numerical features
  - Feature selection
- **Output**: Processed features, preprocessing pipeline

### `03_model_experimentation.ipynb`
- **Mục đích**: Model experimentation và hyperparameter tuning
- **Nội dung**:
  - Model training
  - Hyperparameter tuning
  - Model comparison
  - Cross-validation
  - MLflow tracking
- **Output**: Best models, hyperparameters, metrics

## Guidelines

### 1. Notebook Organization

**Naming Convention**:
- Prefix với số thứ tự: `01_`, `02_`, `03_`
- Use descriptive names
- Keep names short

**Structure**:
```markdown
# Title
## Introduction
## Data Loading
## Analysis/Experimentation
## Results
## Conclusions
```

### 2. Best Practices

**Code Quality**:
- Use clear variable names
- Add comments cho complex logic
- Keep cells focused
- Remove unnecessary code

**Documentation**:
- Add markdown cells cho explanations
- Document assumptions
- Explain visualizations
- Note findings

**Reproducibility**:
- Set random seeds
- Document dependencies
- Save intermediate results
- Version control notebooks

### 3. Data Access

```python
# Load data
import pandas as pd
df = pd.read_csv('../data/processed/credit_scoring/train.csv')

# Use project modules
import sys
sys.path.append('../')
from src.training.data_loader import load_data
```

### 4. MLflow Integration

```python
import mlflow
mlflow.set_tracking_uri("sqlite:///../mlruns/mlflow.db")
mlflow.set_experiment("experiment_name")

with mlflow.start_run():
    # Training code
    mlflow.log_params(params)
    mlflow.log_metrics(metrics)
    mlflow.sklearn.log_model(model, "model")
```

### 5. Visualization

- Use consistent style
- Add titles và labels
- Save important plots
- Use appropriate chart types

### 6. Model-Specific Notebooks

Có thể tạo notebooks riêng cho từng model:
```
notebooks/
├── credit_scoring/
│   ├── 01_eda.ipynb
│   ├── 02_feature_engineering.ipynb
│   └── 03_experimentation.ipynb
└── fraud_detection/
    └── ...
```

## Workflow

### 1. EDA Phase
1. Load raw data
2. Explore data structure
3. Identify issues (missing values, outliers)
4. Visualize distributions
5. Document findings

### 2. Feature Engineering Phase
1. Create new features
2. Transform features
3. Encode categorical variables
4. Scale numerical features
5. Select important features

### 3. Experimentation Phase
1. Train baseline models
2. Try different algorithms
3. Tune hyperparameters
4. Compare models
5. Select best model

## Output

Notebooks nên produce:
- **Insights**: Findings từ analysis
- **Features**: Engineered features
- **Models**: Trained models (saved to MLflow)
- **Visualizations**: Important plots
- **Documentation**: Notes và conclusions

## Dependencies

- **jupyter/jupyterlab**: Notebook environment
- **pandas**: Data manipulation
- **numpy**: Numerical computing
- **matplotlib/seaborn**: Visualization
- **scikit-learn**: ML algorithms
- **mlflow**: Model tracking

## Best Practices

### 1. Version Control
- Commit notebooks vào git
- Clear outputs trước khi commit (optional)
- Document changes

### 2. Sharing
- Export to HTML/PDF cho sharing
- Use nbconvert để convert formats
- Share insights, not just code

### 3. Performance
- Use sampling cho large datasets
- Cache expensive computations
- Use progress bars

### 4. Security
- Don't commit sensitive data
- Remove API keys và secrets
- Sanitize outputs

## Troubleshooting

### Kernel issues
- Check Python environment
- Verify dependencies
- Restart kernel

### Import errors
- Check PYTHONPATH
- Verify module paths
- Install missing packages

### Memory issues
- Use data sampling
- Process in chunks
- Clear variables

