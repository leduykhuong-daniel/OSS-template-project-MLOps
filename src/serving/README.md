# Serving Module (`src/serving/`)

## Vai trò

Module này chứa code để serve machine learning models qua REST API, hỗ trợ cả single-model và multi-model serving với routing thông minh.

## Cấu trúc

```
serving/
├── api/                    # FastAPI application
│   ├── main.py            # FastAPI app entry point
│   ├── routes.py           # Single-model routes (legacy)
│   ├── multi_model_routes.py  # Multi-model routes
│   └── models.py           # Pydantic models
├── predictor.py            # Model prediction logic
├── preprocessor.py         # Preprocessing for serving
└── multi_model_router.py  # Multi-model router
```

## Components

### `api/main.py`
- **Chức năng**: FastAPI application entry point
- **Features**:
  - CORS middleware
  - Health check endpoints
  - Include single-model và multi-model routes
  - Startup/shutdown events

### `api/routes.py`
- **Chức năng**: Legacy single-model API routes
- **Endpoints**:
  - `POST /api/v1/predict`: Single model prediction
  - `GET /api/v1/health`: Health check

### `api/multi_model_routes.py`
- **Chức năng**: Multi-model API routes
- **Endpoints**:
  - `GET /api/v1/models`: List all models
  - `GET /api/v1/models/{model_id}`: Get model info
  - `POST /api/v1/models/{model_id}/predict`: Predict with specific model
  - `POST /api/v1/workflows/{workflow_name}/predict`: Workflow prediction
  - `POST /api/v1/models/{model_id}/reload`: Reload model

### `api/models.py`
- **Chức năng**: Pydantic models cho request/response validation
- **Models**:
  - `PredictionRequest`: Input validation
  - `PredictionResponse`: Output format
  - `HealthResponse`: Health check response

### `predictor.py`
- **Chức năng**: Model prediction logic
- **Classes**:
  - `ModelPredictor`: Single model predictor
- **Features**:
  - Load model from file
  - Make predictions
  - Get prediction probabilities

### `multi_model_router.py`
- **Chức năng**: Multi-model routing và management
- **Classes**:
  - `MultiModelRouter`: Router cho nhiều models
- **Features**:
  - Dynamic model loading
  - Lazy loading (load on demand)
  - Model reloading
  - Batch prediction support

### `preprocessor.py`
- **Chức năng**: Preprocessing cho serving pipeline
- **Classes**:
  - `ServingPreprocessor`: Preprocessor cho serving
- **Usage**: Transform input features trước khi predict

## Guidelines

### 1. API Usage

#### Single Model (Legacy)
```bash
POST /api/v1/predict
{
    "features": [1.0, 2.0, 3.0, 4.0]
}
```

#### Multi-Model
```bash
# List models
GET /api/v1/models

# Predict with specific model
POST /api/v1/models/credit_scoring/predict
{
    "features": [1.0, 2.0, 3.0, 4.0]
}

# Workflow prediction
POST /api/v1/workflows/credit_approval_workflow/predict
{
    "features": [1.0, 2.0, 3.0, 4.0]
}
```

### 2. Model Loading
- Models được load lazy (khi cần)
- Production models được load on startup
- Support reloading để update models không cần restart

### 3. Error Handling
- Validate input features
- Handle model not found errors
- Return proper HTTP status codes
- Log errors for debugging

### 4. Performance
- Cache loaded models in memory
- Support batch prediction
- Async endpoints cho better performance
- Health checks để monitor service

### 5. Security
- Input validation với Pydantic
- Rate limiting (implement nếu cần)
- Authentication/Authorization (add nếu cần)
- CORS configuration

## Testing

- Unit tests cho từng component
- Integration tests cho API endpoints
- Load testing cho performance
- E2E tests cho workflows

## Deployment

### Local Development
```bash
uvicorn src.serving.api.main:app --reload --port 8000
```

### Production
- Deploy với Docker (xem `docker/Dockerfile.serving`)
- Deploy với Kubernetes (xem `k8s/`)
- Use gunicorn với multiple workers

## Monitoring

- Health check endpoint: `/api/v1/health`
- Metrics endpoint: `/metrics` (nếu setup Prometheus)
- Logging: Tất cả requests được log
- Error tracking: Log errors với stack traces

## Dependencies

- `fastapi`: API framework
- `uvicorn`: ASGI server
- `pydantic`: Data validation
- `joblib`: Model loading

