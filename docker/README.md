# Docker (`docker/`)

## Vai trò

Thư mục này chứa Docker configurations để containerize training và serving applications, giúp đảm bảo consistency giữa các môi trường và dễ dàng deployment.

## Files

### `Dockerfile.training`
- **Chức năng**: Docker image cho training environment
- **Base**: `python:3.10-slim`
- **Contents**:
  - System dependencies
  - Python dependencies
  - Source code
  - Training entry point

### `Dockerfile.serving`
- **Chức năng**: Docker image cho serving API
- **Base**: `python:3.10-slim`
- **Contents**:
  - System dependencies
  - Python dependencies
  - Source code
  - Models
  - FastAPI application

### `docker-compose.yml`
- **Chức năng**: Local development setup với multiple services
- **Services**:
  - `mlops-api`: Model serving API
  - `mlflow`: MLflow tracking server
- **Usage**: `docker-compose up`

## Guidelines

### 1. Building Images

**Training Image**:
```bash
docker build -f docker/Dockerfile.training -t mlops-training:latest .
```

**Serving Image**:
```bash
docker build -f docker/Dockerfile.serving -t mlops-serving:latest .
```

### 2. Running Containers

**Training Container**:
```bash
docker run --rm \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/models:/app/models \
  mlops-training:latest \
  python -m src.training.trainer --config config/training_config.yaml
```

**Serving Container**:
```bash
docker run -d \
  -p 8000:8000 \
  -v $(pwd)/models:/app/models \
  mlops-serving:latest
```

### 3. Docker Compose

**Start services**:
```bash
docker-compose -f docker/docker-compose.yml up -d
```

**Stop services**:
```bash
docker-compose -f docker/docker-compose.yml down
```

**View logs**:
```bash
docker-compose -f docker/docker-compose.yml logs -f
```

### 4. Best Practices

**Image Size**:
- Use slim base images
- Multi-stage builds nếu cần
- Remove unnecessary files
- Use .dockerignore

**Security**:
- Don't run as root
- Use specific versions
- Scan images for vulnerabilities
- Keep images updated

**Caching**:
- Order Dockerfile layers wisely
- Copy dependencies trước source code
- Use build cache effectively

### 5. .dockerignore

Create `.dockerignore` để exclude files:
```
__pycache__
*.pyc
.git
.venv
venv
*.log
data/
mlruns/
.pytest_cache
```

## Development Workflow

### 1. Local Development
```bash
# Build image
docker build -f docker/Dockerfile.serving -t mlops-api:dev .

# Run với volume mounts
docker run -p 8000:8000 \
  -v $(pwd)/src:/app/src \
  -v $(pwd)/models:/app/models \
  mlops-api:dev
```

### 2. Testing
```bash
# Build test image
docker build -f docker/Dockerfile.serving -t mlops-api:test .

# Run tests
docker run --rm mlops-api:test pytest tests/
```

### 3. Production
```bash
# Build production image
docker build -f docker/Dockerfile.serving -t mlops-api:v1.0.0 .

# Tag và push
docker tag mlops-api:v1.0.0 registry.example.com/mlops-api:v1.0.0
docker push registry.example.com/mlops-api:v1.0.0
```

## Dependencies

- **Docker**: Container runtime
- **docker-compose**: Multi-container orchestration
- Base images: `python:3.10-slim`

## Troubleshooting

### Build failures
- Check Dockerfile syntax
- Verify base image exists
- Check network connectivity
- Review build logs

### Runtime errors
- Check container logs
- Verify volume mounts
- Check environment variables
- Review resource limits

### Performance issues
- Optimize image size
- Use appropriate resources
- Check network configuration
- Monitor container metrics

