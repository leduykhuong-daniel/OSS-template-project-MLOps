# Scripts (`scripts/`)

## Vai trò

Thư mục này chứa các utility scripts để setup, train, deploy, và quản lý dự án. Scripts giúp tự động hóa các tasks thường xuyên.

## Scripts

### `setup.sh`
- **Chức năng**: Setup môi trường development
- **Tasks**:
  - Tạo virtual environment
  - Install dependencies
  - Initialize DVC
  - Tạo directories
- **Usage**: `./scripts/setup.sh`

### `train.sh`
- **Chức năng**: Train model (legacy single-model hoặc multi-model)
- **Usage**:
  ```bash
  # Single model (legacy)
  ./scripts/train.sh --config config/training_config.yaml
  
  # Multi-model
  ./scripts/train.sh credit_scoring
  ```

### `train_model.sh`
- **Chức năng**: Train một model cụ thể
- **Usage**: `./scripts/train_model.sh <model_id>`
- **Example**: `./scripts/train_model.sh credit_scoring`

### `train_stage.sh`
- **Chức năng**: Train tất cả models trong một stage
- **Usage**: `./scripts/train_stage.sh <stage>`
- **Example**: `./scripts/train_stage.sh underwriting`

### `list_models.sh`
- **Chức năng**: List tất cả models trong catalog
- **Usage**: `./scripts/list_models.sh`
- **Output**: Model list với metadata

### `deploy.sh`
- **Chức năng**: Deploy models lên production
- **Tasks**:
  - Build Docker images
  - Push to registry
  - Deploy to Kubernetes
- **Usage**: `./scripts/deploy.sh`

## Guidelines

### 1. Script Execution

**Make executable**:
```bash
chmod +x scripts/*.sh
```

**Run scripts**:
```bash
# From project root
./scripts/setup.sh

# Or with bash
bash scripts/setup.sh
```

### 2. Script Development

**Best Practices**:
- Use `set -e` để exit on error
- Check prerequisites
- Provide clear error messages
- Support command-line arguments
- Add help/usage information

**Template**:
```bash
#!/bin/bash

set -e

# Check prerequisites
if [ ! -f "requirements.txt" ]; then
    echo "Error: requirements.txt not found"
    exit 1
fi

# Main logic
echo "Starting task..."
# ...

echo "Task completed successfully!"
```

### 3. Environment Variables

Scripts có thể sử dụng environment variables:
```bash
# Set variables
export MODEL_ID="credit_scoring"
export VERSION="v1.0.0"

# Use in script
./scripts/train_model.sh "$MODEL_ID"
```

### 4. Error Handling

```bash
# Check if command succeeded
if ! command; then
    echo "Error: command failed"
    exit 1
fi

# Check if file exists
if [ ! -f "$file" ]; then
    echo "Error: $file not found"
    exit 1
fi
```

### 5. Logging

```bash
# Log to file
./scripts/train.sh 2>&1 | tee logs/training.log

# Log with timestamp
echo "[$(date)] Starting training..." >> logs/training.log
```

## Custom Scripts

Có thể tạo custom scripts cho specific tasks:

### Example: `scripts/validate_model.sh`
```bash
#!/bin/bash

set -e

MODEL_ID=$1

if [ -z "$MODEL_ID" ]; then
    echo "Usage: $0 <model_id>"
    exit 1
fi

echo "Validating model: $MODEL_ID"

# Validation logic
python -c "
from src.common.model_registry import ModelRegistry
registry = ModelRegistry()
model = registry.get_model('$MODEL_ID')
if model:
    print(f'Model {MODEL_ID} found')
else:
    print(f'Model {MODEL_ID} not found')
    exit(1)
"
```

## Best Practices

### 1. Script Organization
- Keep scripts focused
- Use descriptive names
- Document usage
- Add comments

### 2. Portability
- Use standard shell commands
- Avoid hardcoded paths
- Support different environments
- Check dependencies

### 3. Security
- Don't hardcode secrets
- Use environment variables
- Validate inputs
- Sanitize outputs

### 4. Testing
- Test scripts locally
- Test với different inputs
- Test error cases
- Document known issues

## Dependencies

Scripts có thể depend on:
- Python environment
- Project modules
- External tools (Docker, kubectl, etc.)
- Environment variables

## Troubleshooting

### Permission denied
```bash
chmod +x scripts/script_name.sh
```

### Command not found
- Check PATH
- Use full paths
- Verify dependencies

### Script errors
- Check error messages
- Verify inputs
- Review script logic
- Check logs

