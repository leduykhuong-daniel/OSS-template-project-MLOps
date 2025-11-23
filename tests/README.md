# Tests (`tests/`)

## Vai trò

Thư mục này chứa tất cả test files cho dự án, được tổ chức theo test types: unit tests, integration tests, và end-to-end tests.

## Cấu trúc

```
tests/
├── unit/                  # Unit tests - Test individual components
├── integration/           # Integration tests - Test component interactions
└── e2e/                  # End-to-end tests - Test complete workflows
```

## Test Types

### Unit Tests (`tests/unit/`)
- **Mục đích**: Test individual functions và classes
- **Scope**: Single component
- **Speed**: Fast
- **Examples**:
  - Test data loading functions
  - Test preprocessing logic
  - Test utility functions

### Integration Tests (`tests/integration/`)
- **Mục đích**: Test interactions giữa components
- **Scope**: Multiple components
- **Speed**: Medium
- **Examples**:
  - Test training pipeline
  - Test API endpoints
  - Test model serving

### End-to-End Tests (`tests/e2e/`)
- **Mục đích**: Test complete workflows
- **Scope**: Entire system
- **Speed**: Slow
- **Examples**:
  - Test credit approval workflow
  - Test model deployment
  - Test monitoring pipeline

## Guidelines

### 1. Test Organization

**Naming Convention**:
- Test files: `test_*.py`
- Test functions: `test_*()`
- Test classes: `Test*`

**Structure**:
```python
# tests/unit/test_data_loader.py
import pytest
from src.training.data_loader import load_data

def test_load_data_csv(tmp_path):
    # Test implementation
    pass
```

### 2. Writing Tests

**Unit Test Example**:
```python
import pytest
from src.training.data_loader import split_data
import pandas as pd

def test_split_data():
    df = pd.DataFrame({
        'feature1': [1, 2, 3, 4, 5],
        'target': [0, 1, 0, 1, 0]
    })
    
    X_train, X_test, y_train, y_test = split_data(
        df, 'target', test_size=0.4, random_state=42
    )
    
    assert len(X_train) == 3
    assert len(X_test) == 2
    assert len(y_train) == 3
    assert len(y_test) == 2
```

**Integration Test Example**:
```python
import pytest
from src.training.multi_model_trainer import MultiModelTrainer

def test_train_model_integration():
    trainer = MultiModelTrainer()
    # Mock data và test training pipeline
    pass
```

### 3. Test Fixtures

**Using pytest fixtures**:
```python
import pytest

@pytest.fixture
def sample_data():
    return pd.DataFrame({
        'feature1': [1, 2, 3],
        'target': [0, 1, 0]
    })

def test_function(sample_data):
    # Use fixture
    result = function(sample_data)
    assert result is not None
```

### 4. Mocking

**Mock external dependencies**:
```python
from unittest.mock import Mock, patch

@patch('src.training.data_loader.load_data')
def test_trainer_with_mock(mock_load):
    mock_load.return_value = pd.DataFrame()
    # Test với mocked data
    pass
```

### 5. Test Coverage

**Run tests với coverage**:
```bash
pytest tests/ --cov=src --cov-report=html
```

**Target coverage**: > 80% cho critical components

## Running Tests

### Run all tests
```bash
pytest tests/
```

### Run specific test type
```bash
pytest tests/unit/
pytest tests/integration/
pytest tests/e2e/
```

### Run specific test file
```bash
pytest tests/unit/test_data_loader.py
```

### Run với verbose output
```bash
pytest tests/ -v
```

### Run với coverage
```bash
pytest tests/ --cov=src --cov-report=term-missing
```

## Best Practices

### 1. Test Design
- **Arrange-Act-Assert**: Clear test structure
- **One assertion per test**: Focused tests
- **Test edge cases**: Boundary conditions
- **Test error cases**: Exception handling

### 2. Test Data
- Use fixtures cho reusable data
- Create minimal test data
- Use mocks cho external dependencies
- Clean up after tests

### 3. Test Maintenance
- Keep tests updated với code changes
- Remove obsolete tests
- Refactor tests khi cần
- Document complex tests

### 4. CI/CD Integration
- Run tests trong CI pipeline
- Fail build nếu tests fail
- Generate coverage reports
- Track test metrics

## Dependencies

- **pytest**: Testing framework
- **pytest-cov**: Coverage plugin
- **pytest-mock**: Mocking support
- **pytest-asyncio**: Async test support

## Troubleshooting

### Tests not found
- Check test file naming
- Verify pytest configuration
- Check PYTHONPATH

### Import errors
- Verify module paths
- Check __init__.py files
- Install test dependencies

### Test failures
- Check error messages
- Review test logic
- Verify test data
- Check dependencies

