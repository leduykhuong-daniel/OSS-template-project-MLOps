# Common Utilities (`src/common/`)

## Vai trò

Module này chứa các utilities được dùng chung trong toàn bộ dự án, bao gồm configuration management, logging, model registry, và các helper functions.

## Files

### `config.py`
- **Chức năng**: Configuration management
- **Functions**:
  - `load_config()`: Load config từ YAML file
  - `get_env_var()`: Get environment variables
- **Features**:
  - Support environment variable substitution
  - YAML parsing
  - Config validation

### `logger.py`
- **Chức năng**: Logging utilities
- **Functions**:
  - `setup_logger()`: Setup logger với console và file handlers
- **Features**:
  - Configurable log levels
  - File và console logging
  - Custom format strings

### `model_registry.py`
- **Chức năng**: Model registry manager cho multi-model support
- **Classes**:
  - `ModelRegistry`: Quản lý model catalog
  - `ModelMetadata`: Model metadata structure
  - `ModelStatus`: Model status enum
- **Features**:
  - Load model catalog từ YAML
  - Query models theo stage, status, type
  - Dependency management
  - Workflow support
  - Model versioning

### `utils.py`
- **Chức năng**: Common utility functions
- **Functions**:
  - `save_json()`: Save data to JSON file
  - `load_json()`: Load data from JSON file
  - `calculate_file_hash()`: Calculate SHA256 hash
- **Usage**: Helper functions cho các modules khác

## Guidelines

### 1. Configuration Management

```python
from src.common.config import load_config, get_env_var

# Load config file
config = load_config("config/training_config.yaml")

# Get environment variable
api_key = get_env_var("API_KEY", default="default_value")
```

### 2. Logging

```python
from src.common.logger import setup_logger

# Setup logger
logger = setup_logger(
    name="my_module",
    log_level="INFO",
    log_file="logs/my_module.log"
)

# Use logger
logger.info("Information message")
logger.error("Error message")
```

### 3. Model Registry

```python
from src.common.model_registry import ModelRegistry

# Initialize registry
registry = ModelRegistry()

# Get model
model = registry.get_model("credit_scoring")

# List models
models = registry.list_models(stage="underwriting", status="production")

# Get workflow models
workflow_models = registry.get_workflow_models("credit_approval_workflow")
```

### 4. Utilities

```python
from src.common.utils import save_json, load_json, calculate_file_hash

# Save JSON
save_json({"key": "value"}, "output.json")

# Load JSON
data = load_json("input.json")

# Calculate hash
file_hash = calculate_file_hash("model.pkl")
```

## Best Practices

### 1. Configuration
- Sử dụng environment variables cho sensitive data
- Validate config values
- Provide defaults khi có thể
- Document config structure

### 2. Logging
- Sử dụng appropriate log levels (DEBUG, INFO, WARNING, ERROR)
- Include context trong log messages
- Log errors với stack traces
- Rotate log files để tránh disk full

### 3. Model Registry
- Keep catalog file updated
- Validate model dependencies
- Document model metadata
- Version models properly

### 4. Utilities
- Keep functions pure (no side effects)
- Add type hints
- Document function behavior
- Handle errors gracefully

## Dependencies

- `pyyaml`: YAML parsing
- `python-dotenv`: Environment variables
- Standard library: `json`, `hashlib`, `logging`, `os`

## Testing

- Unit tests cho tất cả functions
- Mock external dependencies
- Test error cases
- Test edge cases

