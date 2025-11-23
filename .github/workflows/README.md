# GitHub Actions Workflows (`.github/workflows/`)

## Vai trò

Thư mục này chứa các GitHub Actions workflows để tự động hóa CI/CD pipeline cho dự án MLOps, bao gồm testing, training, và deployment.

## Workflows

### 1. `tests.yml` - Testing Pipeline

**Chức năng**: Chạy tests tự động khi có code changes

**Triggers**:
- Push vào `main` hoặc `develop` branch
- Pull requests vào `main` branch
- Manual trigger (workflow_dispatch)

**Jobs**:
- **test**: Chạy unit tests và integration tests
  - Setup Python environment
  - Install dependencies
  - Run unit tests với coverage
  - Run integration tests
  - Upload coverage report to Codecov

**Usage**:
```bash
# Tự động chạy khi push/PR
# Hoặc manual trigger từ GitHub Actions UI
```

### 2. `training.yml` - Training Pipeline

**Chức năng**: Tự động train models khi có thay đổi trong training code

**Triggers**:
- Push vào `main` branch với changes trong:
  - `src/training/**`
  - `config/training_config.yaml`
- Manual trigger (workflow_dispatch)

**Jobs**:
- **train**: Train model
  - Setup Python environment
  - Install dependencies
  - Run training với config
  - Upload model artifacts

**Usage**:
```bash
# Tự động chạy khi có thay đổi training code
# Hoặc manual trigger để retrain models
```

**Note**: Workflow này hiện tại support legacy single-model training. Để train multi-model, sử dụng:
```yaml
- name: Train model
  run: |
    ./scripts/train_model.sh risk_assessment
```

### 3. `deployment.yml` - Deployment Pipeline

**Chức năng**: Build và deploy models khi có thay đổi trong serving code

**Triggers**:
- Push vào `main` branch với changes trong:
  - `src/serving/**`
  - `docker/Dockerfile.serving`
- Manual trigger (workflow_dispatch)

**Jobs**:
- **build-and-deploy**: Build và deploy
  - Setup Docker Buildx
  - Build Docker image
  - Run tests trong container
  - (Optional) Push to registry
  - (Optional) Deploy to Kubernetes

**Usage**:
```bash
# Tự động chạy khi có thay đổi serving code
# Hoặc manual trigger để deploy
```

## Guidelines

### 1. Workflow Structure

**Standard Structure**:
```yaml
name: Workflow Name

on:
  # Triggers
  push:
    branches: [main]
    paths: ['path/to/watch']
  workflow_dispatch:

jobs:
  job_name:
    runs-on: ubuntu-latest
    steps:
      - name: Step name
        run: command
```

### 2. Triggers

**Path-based Triggers**:
- Chỉ chạy workflow khi files trong specific paths thay đổi
- Giúp tránh chạy không cần thiết
- Example: `paths: ['src/training/**', 'config/**']`

**Branch-based Triggers**:
- Chạy trên specific branches
- Common: `main`, `develop`, `release/*`

**Manual Triggers**:
- `workflow_dispatch`: Cho phép manual trigger từ GitHub UI
- Useful cho testing và on-demand runs

### 3. Best Practices

**Caching**:
```yaml
- name: Cache dependencies
  uses: actions/cache@v3
  with:
    path: ~/.cache/pip
    key: ${{ runner.os }}-pip-${{ hashFiles('**/requirements.txt') }}
```

**Secrets Management**:
```yaml
- name: Use secret
  env:
    API_KEY: ${{ secrets.API_KEY }}
  run: echo "Using secret"
```

**Matrix Strategy** (nếu cần test multiple versions):
```yaml
strategy:
  matrix:
    python-version: ['3.9', '3.10', '3.11']
```

**Conditional Steps**:
```yaml
- name: Deploy
  if: github.ref == 'refs/heads/main'
  run: deploy.sh
```

### 4. Multi-Model Training Workflow

**Recommended**: Tạo workflow riêng cho multi-model training:

```yaml
name: Multi-Model Training

on:
  workflow_dispatch:
    inputs:
      model_id:
        description: 'Model ID to train'
        required: true
        type: choice
        options:
          - risk_assessment
          - fraud_detection
          - premium_calculation
          # ... other models
      stage:
        description: 'Stage to train all models'
        required: false
        type: string

jobs:
  train:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'
      
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
      
      - name: Train model
        run: |
          if [ -n "${{ github.event.inputs.model_id }}" ]; then
            ./scripts/train_model.sh ${{ github.event.inputs.model_id }}
          elif [ -n "${{ github.event.inputs.stage }}" ]; then
            ./scripts/train_stage.sh ${{ github.event.inputs.stage }}
          fi
      
      - name: Upload artifacts
        uses: actions/upload-artifact@v3
        with:
          name: model-artifacts
          path: models/
```

### 5. Environment Variables

**Set trong GitHub Secrets**:
- `MLFLOW_TRACKING_URI`: MLflow tracking URI
- `DOCKER_REGISTRY`: Docker registry URL
- `KUBECONFIG`: Kubernetes config (encoded)
- `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`: AWS credentials (nếu dùng S3)

**Use trong workflows**:
```yaml
env:
  MLFLOW_TRACKING_URI: ${{ secrets.MLFLOW_TRACKING_URI }}
```

### 6. Artifacts Management

**Upload Artifacts**:
```yaml
- name: Upload model
  uses: actions/upload-artifact@v3
  with:
    name: model-artifacts
    path: models/
    retention-days: 30
```

**Download Artifacts** (trong job khác):
```yaml
- name: Download model
  uses: actions/download-artifact@v3
  with:
    name: model-artifacts
    path: models/
```

## Customization

### Thêm Workflow mới

1. Tạo file `.yml` trong `workflows/`
2. Define triggers và jobs
3. Test với manual trigger
4. Monitor runs trong GitHub Actions tab

### Update Existing Workflows

**Training Workflow** - Để support multi-model:
```yaml
- name: Train model
  run: |
    # Option 1: Train specific model
    ./scripts/train_model.sh risk_assessment
    
    # Option 2: Train all models in stage
    ./scripts/train_stage.sh underwriting
```

**Deployment Workflow** - Thêm deployment steps:
```yaml
- name: Push to registry
  run: |
    docker tag mlops-model-serving:latest ${{ secrets.DOCKER_REGISTRY }}/mlops-model-serving:latest
    docker push ${{ secrets.DOCKER_REGISTRY }}/mlops-model-serving:latest

- name: Deploy to Kubernetes
  run: |
    kubectl set image deployment/mlops-model-serving \
      mlops-api=${{ secrets.DOCKER_REGISTRY }}/mlops-model-serving:latest
```

## Monitoring

**View Workflow Runs**:
- GitHub Actions tab trong repository
- Check status, logs, và artifacts
- Debug failed runs

**Notifications**:
- Email notifications (configure trong GitHub settings)
- Slack/Discord integration (nếu setup)
- Status badges (add vào README)

## Troubleshooting

### Workflow không chạy
- Check trigger conditions
- Verify file paths trong `paths` filter
- Check branch names

### Tests fail
- Review test logs
- Check dependencies
- Verify test data

### Build fails
- Check Dockerfile syntax
- Verify dependencies
- Review build logs

### Deployment fails
- Check credentials/secrets
- Verify registry access
- Review deployment logs

## Dependencies

- **GitHub Actions**: CI/CD platform
- **Docker**: Container builds
- **Python**: Testing và training
- **pytest**: Testing framework

## Best Practices

1. **Keep workflows focused**: Mỗi workflow một mục đích
2. **Use path filters**: Tránh chạy không cần thiết
3. **Cache dependencies**: Tăng tốc builds
4. **Fail fast**: Check early và fail nhanh
5. **Document changes**: Comment trong workflows
6. **Test locally**: Test commands trước khi commit
7. **Monitor costs**: GitHub Actions có limits

## Examples

### Scheduled Training
```yaml
on:
  schedule:
    - cron: '0 0 * * *'  # Daily at midnight
  workflow_dispatch:
```

### Multi-job Pipeline
```yaml
jobs:
  test:
    # Test job
  build:
    needs: test
    # Build job
  deploy:
    needs: build
    # Deploy job
```

### Conditional Deployment
```yaml
- name: Deploy to production
  if: github.ref == 'refs/heads/main' && github.event_name == 'push'
  run: deploy.sh
```

