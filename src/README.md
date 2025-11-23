# Source Code (`src/`)

## Vai trò

Thư mục này chứa toàn bộ source code Python của dự án MLOps, được tổ chức theo modules để hỗ trợ training, serving và các utilities chung.

## Cấu trúc

```
src/
├── training/          # Training module - Phát triển và training models
├── serving/           # Serving module - API và model serving
└── common/            # Common utilities - Shared code
```

## Modules

### `training/`
Module chứa code để training và đánh giá models:
- `data_loader.py`: Load và split data
- `preprocessor.py`: Data preprocessing
- `trainer.py`: Model training logic
- `evaluator.py`: Model evaluation
- `multi_model_trainer.py`: Multi-model training support

### `serving/`
Module chứa code để serve models qua API:
- `api/`: FastAPI application và routes
- `predictor.py`: Model prediction logic
- `preprocessor.py`: Preprocessing cho serving
- `multi_model_router.py`: Multi-model routing

### `common/`
Module chứa utilities được dùng chung:
- `config.py`: Configuration management
- `logger.py`: Logging utilities
- `model_registry.py`: Model registry manager
- `utils.py`: Common utility functions

## Guidelines

### 1. Code Organization
- Mỗi module nên có `__init__.py` để trở thành Python package
- Tách biệt concerns: training, serving, và common utilities
- Sử dụng type hints cho tất cả functions

### 2. Import Rules
- Import từ `src.common` cho shared utilities
- Không import trực tiếp giữa `training` và `serving` (nếu không cần thiết)
- Sử dụng absolute imports: `from src.common.config import load_config`

### 3. Testing
- Mỗi module nên có tests tương ứng trong `tests/`
- Unit tests cho từng function/class
- Integration tests cho workflows

### 4. Documentation
- Docstrings cho tất cả classes và functions
- Type hints cho parameters và return values
- Examples trong docstrings khi cần

### 5. Best Practices
- Follow PEP 8 style guide
- Use logging thay vì print statements
- Handle exceptions properly
- Keep functions small và focused

## Development Workflow

1. **Thêm feature mới**:
   - Tạo branch mới
   - Implement trong module phù hợp
   - Add tests
   - Update documentation

2. **Refactoring**:
   - Đảm bảo tests pass
   - Update imports nếu cần
   - Update documentation

3. **Code Review**:
   - Check code style
   - Verify tests coverage
   - Review documentation

## Dependencies

Các dependencies chính:
- `mlflow`: Model tracking
- `fastapi`: API framework
- `pandas`, `numpy`: Data processing
- `scikit-learn`: ML algorithms
- `pydantic`: Data validation

Xem `requirements.txt` ở root để biết đầy đủ dependencies.

