# Data Directory (`data/`)

## Vai trò

Thư mục này chứa tất cả dữ liệu của dự án, được tổ chức theo model và chia thành raw data và processed data. **Lưu ý**: Dữ liệu được gitignored và quản lý bằng DVC (Data Version Control).

## Cấu trúc

```
data/
├── raw/                    # Raw data - Dữ liệu gốc chưa xử lý
│   ├── credit_scoring/
│   ├── fraud_detection/
│   └── ...
└── processed/              # Processed data - Dữ liệu đã xử lý
    ├── credit_scoring/
    │   ├── train.csv
    │   └── test.csv
    ├── fraud_detection/
    └── ...
```

## Guidelines

### 1. Data Organization

**Theo Model**:
- Mỗi model có thư mục riêng trong `raw/` và `processed/`
- Tên thư mục phải match với `model_id` trong catalog

**Raw Data** (`data/raw/{model_id}/`):
- Chứa dữ liệu gốc từ sources
- Không được modify
- Có thể có nhiều files (CSV, Parquet, JSON, etc.)
- Document data source và schema

**Processed Data** (`data/processed/{model_id}/`):
- Chứa dữ liệu đã được xử lý
- Standard format: `train.csv`, `test.csv`, `val.csv`
- Ready for training
- Có thể có feature files, preprocessed data, etc.

### 2. Data Versioning với DVC

**Setup DVC**:
```bash
# Initialize DVC
dvc init

# Add remote storage
dvc remote add -d storage s3://your-bucket/data

# Track data
dvc add data/raw/credit_scoring/
dvc add data/processed/credit_scoring/
```

**Version Control**:
```bash
# Add data to DVC
dvc add data/raw/credit_scoring/train.csv

# Commit DVC files
git add data/raw/credit_scoring/train.csv.dvc
git commit -m "Add credit scoring training data"

# Push to remote
dvc push
```

**Pull Data**:
```bash
# Pull data from remote
dvc pull
```

### 3. Data Formats

**Supported Formats**:
- CSV: Cho tabular data
- Parquet: Cho large datasets (faster, compressed)
- Pickle: Cho Python objects
- JSON: Cho structured data

**Naming Conventions**:
- `train.csv`, `test.csv`, `val.csv`: Standard splits
- `{model_id}_train_v{version}.csv`: Versioned data
- `features.csv`, `targets.csv`: Separated features/targets

### 4. Data Quality

**Before Processing**:
- Validate data schema
- Check for missing values
- Detect outliers
- Verify data types

**After Processing**:
- Verify train/test split
- Check data balance
- Validate feature distributions
- Ensure no data leakage

### 5. Data Privacy & Security

- **Sensitive Data**: Không commit vào git
- **PII**: Remove hoặc anonymize PII
- **Access Control**: Restrict access đến production data
- **Encryption**: Encrypt sensitive data at rest
- **Compliance**: Follow data protection regulations

### 6. Data Documentation

Mỗi dataset nên có documentation:
- **Source**: Nguồn dữ liệu
- **Schema**: Column definitions
- **Size**: Number of rows, columns
- **Date Range**: Time period covered
- **Version**: Data version
- **Preprocessing**: Steps applied

**Example**: `data/raw/credit_scoring/README.md`
```markdown
# Credit Scoring Raw Data

## Source
Internal database - Customer applications

## Schema
- customer_id: Unique customer identifier
- age: Customer age
- income: Monthly income
- credit_score: Credit score
- ...

## Size
- Rows: 100,000
- Columns: 25

## Date Range
2020-01-01 to 2023-12-31

## Version
v1.0.0
```

## Best Practices

### 1. Data Pipeline
```
Raw Data → Data Validation → Preprocessing → Processed Data → Training
```

### 2. Data Splitting
- Use consistent random_state
- Stratified split cho imbalanced data
- Time-based split cho time series
- Document split strategy

### 3. Data Storage
- Use DVC cho versioning
- Store large files externally (S3, GCS)
- Keep metadata in git
- Compress large datasets

### 4. Data Access
```python
from src.training.data_loader import load_data

# Load processed data
df = load_data("data/processed/credit_scoring/train.csv")
```

## Dependencies

- **DVC**: Data version control
- **pandas**: Data manipulation
- **pyarrow**: Parquet support
- **src.training.data_loader**: Data loading utilities

## Troubleshooting

### Data not found
- Check path trong config
- Verify DVC remote connection
- Run `dvc pull` để sync data

### Data format issues
- Check file encoding
- Verify column names
- Validate data types

### Large datasets
- Use Parquet format
- Chunk processing
- Use DVC for storage

