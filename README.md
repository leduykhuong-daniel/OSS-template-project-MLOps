# Template Project MLOps

Template dự án MLOps (Machine Learning Operations) hoàn chỉnh với kiến trúc end-to-end từ training, deployment đến monitoring. **Template này dùng làm tham khảo cho F88 2026** về quản lý mô hình rủi ro (model catalog, registry, lifecycle, multi-model API, workflow) và **thể hiện rõ giá trị khi áp dụng trong bối cảnh Core Lending Lumina OS** — hệ điều hành core lending của F88 với kiến trúc 23 Engine và dòng chảy tín dụng E2E.

## 📋 Mục lục

- [F88 2026 – Tham khảo quản lý mô hình rủi ro](#f88-2026--tham-khảo-quản-lý-mô-hình-rủi-ro) (gồm [giá trị trong Core Lending Lumina OS](#giá-trị-trong-core-lending-lumina-os))
- [Tổng quan](#tổng-quan)
- [Tính năng Multi-Model](#tính-năng-multi-model) ⭐ NEW
- [Kiến trúc MLOps](#kiến-trúc-mlops)
  - [1. Training Phase (Giai đoạn Training)](#1-training-phase-giai-đoạn-training)
  - [2. Deployment Phase (Giai đoạn Deployment)](#2-deployment-phase-giai-đoạn-deployment)
  - [3. Monitoring Phase (Giai đoạn Monitoring)](#3-monitoring-phase-giai-đoạn-monitoring)
- [Cấu trúc dự án](#cấu-trúc-dự-án)
- [Công nghệ sử dụng](#công-nghệ-sử-dụng)
- [Hướng dẫn sử dụng](#hướng-dẫn-sử-dụng)
- [Multi-Model Management](#multi-model-management) ⭐ NEW
- [Workflow MLOps](#workflow-mlops)

## 🎯 Tổng quan

Template này cung cấp một kiến trúc MLOps hoàn chỉnh, tuân theo các best practices trong ngành, giúp bạn xây dựng và vận hành các hệ thống Machine Learning một cách hiệu quả và bền vững.

Kiến trúc được chia thành 3 giai đoạn chính:
- **Training**: Phát triển, training và đánh giá model
- **Deployment**: Đóng gói và triển khai model lên production
- **Monitoring**: Giám sát model và service trong môi trường production

## ⭐ Tính năng Multi-Model

Template này đã được cải tiến để hỗ trợ **quản lý nhiều ML models trong một dự án**, đặc biệt phù hợp cho:

- **Quy trình bảo hiểm số end-to-end** với 10 models ở các giai đoạn khác nhau
- **Workflow phức tạp** với dependencies giữa các models
- **Quản lý lifecycle** đồng nhất cho tất cả models

### Tính năng chính:

✅ **Model Catalog**: Quản lý tập trung tất cả models trong `config/model_catalog.yaml`  
✅ **Model Registry**: Quản lý lifecycle, versioning, và dependencies  
✅ **Multi-Model API**: Serving nhiều models với routing thông minh  
✅ **Workflow Support**: Định nghĩa và chạy workflows end-to-end  
✅ **Per-Model Config**: Mỗi model có config riêng biệt  
✅ **Stage-based Organization**: Tổ chức models theo giai đoạn trong quy trình  
✅ **Dependency Management**: Tự động xử lý dependencies giữa models  

📖 **Xem chi tiết**: [Multi-Model Guide](docs/MULTI_MODEL_GUIDE.md)

## F88 2026 – Tham khảo quản lý mô hình rủi ro

Template này phục vụ **tham khảo kiến trúc và cách tổ chức** cho quản lý mô hình rủi ro (risk models) tại F88 năm 2026:

- **Model Catalog / Registry**: Quản lý tập trung nhiều model rủi ro, versioning, staging (development → staging → production).
- **Workflow theo giai đoạn**: Tổ chức model theo quy trình nghiệp vụ (underwriting, claims, pricing, …) tương tự quy trình bảo hiểm/tín dụng.
- **Multi-model API & deployment**: Pattern serving nhiều model, routing theo `model_id`, workflow end-to-end; có thể áp dụng cho hệ thống scoring/risk tại F88.
- **Monitoring**: Cấu hình mẫu Prometheus/Grafana và alerting cho model và service.

### Giá trị trong Core Lending Lumina OS

**Lumina OS** là hệ điều hành core lending của F88 (kiến trúc 23 Engine, dòng chảy tín dụng E2E, microservice/bounded context). Template MLOps này **bổ sung giá trị** trong bối cảnh đó như sau:

| Giá trị | Mô tả ngắn |
|--------|-------------|
| **Model inventory & lifecycle** | Model Catalog và Registry trong template tương thích với **model inventory** và quy trình credit lifecycle (FraudNet, Asset Validator, Credit Underwriting, Dynamic Pricing, Collection Score, …) — có thể dùng làm pattern cho từng engine hoặc nhóm model trong Lumina OS. |
| **Multi-model serving** | Một API phục vụ nhiều model (routing theo `model_id`), workflow theo stage — phù hợp với kiến trúc **nhiều engine** và luồng tín dụng có nhiều bước scoring/risk. |
| **Versioning & staging** | Versioning model (MLflow) và staging (development → staging → production) hỗ trợ **model risk governance** và thay model an toàn trong vòng đời tín dụng. |
| **Monitoring & model risk** | Cấu hình monitoring (Prometheus/Grafana, alerts) tham khảo cho **model risk monitoring** và báo cáo hiệu suất model theo từng giai đoạn (underwriting, pricing, collection). |
| **Tham chiếu chéo** | Có thể dùng kết hợp với tài liệu **Credit Lifecycle & Model Risk Management** (quy trình E2E, process spec, model inventory) khi thiết kế hoặc triển khai phần ML/model risk trong Lumina OS. |

**Lưu ý:** Đây là template tổng quát (ví dụ bảo hiểm). Dự án thật F88 / Lumina OS cần chỉnh lại catalog, config và dữ liệu theo nội bộ (quy định model risk, SKCL, 23 Engine, v.v.).

## 🏗️ Kiến trúc MLOps

![MLOps Architecture](docs/MLOps%20architecture.jpeg)

*Hình 1: Kiến trúc MLOps end-to-end từ Training, Deployment đến Monitoring*

### 1. Training Phase (Giai đoạn Training)

Giai đoạn này tập trung vào việc phát triển và training model machine learning.

#### 1.1. Data Ingestion & Preparation
- **Data Source**: Nguồn dữ liệu ban đầu (database, data warehouse, files, APIs, etc.)
- **Data Pipeline**: Pipeline xử lý dữ liệu để extract, transform, và load (ETL/ELT)
- **Training Data**: Dữ liệu đã được xử lý sẵn sàng cho training
- **Data Versioning (DVC)**: Quản lý phiên bản dữ liệu sử dụng DVC (Data Version Control)
  - Theo dõi các thay đổi của dataset
  - Đảm bảo reproducibility
  - Quản lý các version khác nhau của dataset

#### 1.2. Experimentation & Development
- **Experiment (Jupyter)**: Môi trường thử nghiệm và phát triển model
  - Jupyter Notebooks cho exploratory data analysis
  - Thử nghiệm các thuật toán và hyperparameters khác nhau
- **Training Code (Python)**: Code Python để training model
  - Modular và có thể tái sử dụng
  - Hỗ trợ nhiều framework ML (scikit-learn, TensorFlow, PyTorch, etc.)

#### 1.3. Code Versioning & CI/CD
- **Code Versioning CI/CD (Git)**: Quản lý phiên bản code và tự động hóa
  - Git cho version control
  - CI/CD pipeline (GitHub Actions, GitLab CI, Jenkins, etc.)
  - Automated testing và validation
  - Automated model training triggers

#### 1.4. Model Training & Evaluation
- **Model Training + Evaluating**: Quá trình training và đánh giá model
  - Training model với dữ liệu đã được version
  - Cross-validation và evaluation metrics
  - Model selection và hyperparameter tuning
- **Apache Airflow**: Orchestration workflow
  - Tự động hóa quy trình training
  - Scheduling và dependency management
  - Retry và error handling

#### 1.5. Model Tracking & Registry
- **Model Tracking (MLflow)**: Theo dõi experiments và model artifacts
  - Logging parameters, metrics, và artifacts
  - So sánh các experiments
  - Reproducibility tracking
- **Model Registry**: Kho lưu trữ model versions
  - Quản lý các version của model
  - Model staging (Staging, Production, Archived)
  - Model metadata và lineage tracking

### 2. Deployment Phase (Giai đoạn Deployment)

Giai đoạn này tập trung vào việc đóng gói và triển khai model lên production.

#### 2.1. Serving Code Development
- **Serving Code (Python)**: Code để serve model
  - Load model từ Model Registry
  - Preprocessing và postprocessing
  - API endpoints definition
- **Code Versioning CI/CD (Git)**: Version control và CI/CD cho serving code
  - Automated testing
  - Automated deployment pipelines

#### 2.2. Containerization
- **Docker**: Containerization của serving application
  - Tạo Docker image cho model serving
  - Đảm bảo consistency giữa các môi trường
  - Dependency management

#### 2.3. API Endpoint
- **APIs Endpoint (FastAPI)**: REST API để expose model
  - High-performance async API framework
  - Auto-generated API documentation
  - Request/response validation
  - Health check endpoints

#### 2.4. Orchestration & Deployment
- **Kubernetes (k8s) Cluster**: Container orchestration
  - Auto-scaling based on load
  - Load balancing
  - Rolling updates và rollback
  - Resource management
- **Pod**: Container instances chạy trong Kubernetes cluster

#### 2.5. Application Integration
- **Your Application/UI**: Ứng dụng hoặc UI tiêu thụ model predictions
  - Web applications
  - Mobile apps
  - Other microservices

### 3. Monitoring Phase (Giai đoạn Monitoring)

Giai đoạn này tập trung vào việc giám sát model và infrastructure trong production.

#### 3.1. Model Monitoring
- **Model Monitoring**: Giám sát performance của model
  - Prediction accuracy tracking
  - Data drift detection
  - Concept drift detection
  - Prediction distribution monitoring
  - Model performance metrics (latency, throughput)

#### 3.2. Service Monitoring
- **Service Monitoring**: Giám sát health của service và infrastructure
  - API response times
  - Error rates và status codes
  - Resource utilization (CPU, memory, disk)
  - Request rates và throughput
  - Service availability và uptime

#### 3.3. Feedback Loop
- **Feedback Loop**: Vòng lặp phản hồi từ monitoring về experimentation
  - Insights từ monitoring trigger new experiments
  - Model retraining khi phát hiện drift
  - Continuous improvement cycle

## 📁 Cấu trúc dự án

```
template-project-MLOps/
│
├── README.md                          # File này
├── .gitignore                         # Git ignore rules
├── requirements.txt                   # Python dependencies
├── setup.py                           # Package setup
│
├── data/                              # Data directory
│   ├── raw/                           # Raw data (gitignored, use DVC)
│   ├── processed/                     # Processed data (gitignored, use DVC)
│   └── .dvc/                          # DVC configuration
│
├── notebooks/                         # Jupyter notebooks
│   ├── 01_exploratory_data_analysis.ipynb
│   ├── 02_feature_engineering.ipynb
│   └── 03_model_experimentation.ipynb
│
├── src/                               # Source code
│   ├── training/                      # Training code
│   │   ├── __init__.py
│   │   ├── data_loader.py            # Data loading utilities
│   │   ├── preprocessor.py           # Data preprocessing
│   │   ├── trainer.py                # Model training logic
│   │   └── evaluator.py              # Model evaluation
│   │
│   ├── serving/                       # Serving code
│   │   ├── __init__.py
│   │   ├── api/                      # API endpoints
│   │   │   ├── __init__.py
│   │   │   ├── main.py               # FastAPI application
│   │   │   ├── models.py             # Pydantic models
│   │   │   └── routes.py             # API routes
│   │   ├── predictor.py              # Model prediction logic
│   │   └── preprocessor.py           # Preprocessing for serving
│   │
│   └── common/                        # Shared utilities
│       ├── __init__.py
│       ├── config.py                  # Configuration management
│       ├── logger.py                  # Logging utilities
│       └── utils.py                   # Common utilities
│
├── models/                            # Model artifacts (gitignored, use MLflow)
│   └── .gitkeep
│
├── mlruns/                            # MLflow tracking (gitignored)
│   └── .gitkeep
│
├── airflow/                           # Apache Airflow DAGs
│   ├── dags/
│   │   ├── training_dag.py           # Training workflow DAG
│   │   └── evaluation_dag.py         # Evaluation workflow DAG
│   └── requirements.txt
│
├── docker/                             # Docker configurations
│   ├── Dockerfile.training            # Dockerfile for training
│   ├── Dockerfile.serving             # Dockerfile for serving
│   └── docker-compose.yml             # Local development setup
│
├── k8s/                                # Kubernetes manifests
│   ├── deployment.yaml                # Deployment configuration
│   ├── service.yaml                   # Service configuration
│   ├── configmap.yaml                 # ConfigMap
│   └── ingress.yaml                   # Ingress configuration
│
├── monitoring/                         # Monitoring configurations
│   ├── prometheus/                    # Prometheus configs
│   │   └── prometheus.yml
│   ├── grafana/                       # Grafana dashboards
│   │   └── dashboards/
│   └── alerts/                        # Alerting rules
│       └── alerts.yml
│
├── tests/                              # Tests
│   ├── unit/                          # Unit tests
│   ├── integration/                   # Integration tests
│   └── e2e/                           # End-to-end tests
│
├── scripts/                            # Utility scripts
│   ├── setup.sh                       # Setup script
│   ├── train.sh                       # Training script
│   └── deploy.sh                      # Deployment script
│
├── .github/                            # GitHub configurations
│   └── workflows/                     # GitHub Actions CI/CD
│       ├── training.yml               # Training pipeline
│       ├── deployment.yml             # Deployment pipeline
│       └── tests.yml                  # Testing pipeline
│
├── docs/                               # Documentation
│   ├── MLOps architecture.jpeg        # Architecture diagram
│   ├── setup_guide.md                 # Setup guide
│   ├── training_guide.md              # Training guide
│   └── deployment_guide.md            # Deployment guide
│
└── config/                             # Configuration files
    ├── model_catalog.yaml             # ⭐ Model catalog (multi-model management)
    ├── training_config.yaml           # Training configuration (legacy)
    ├── serving_config.yaml            # Serving configuration
    ├── monitoring_config.yaml         # Monitoring configuration
    └── models/                        # ⭐ Per-model configurations
        ├── credit_scoring_config.yaml
        ├── fraud_detection_config.yaml
        └── ...
```

## 🛠️ Công nghệ sử dụng

### Data & Versioning
- **DVC (Data Version Control)**: Quản lý phiên bản dữ liệu
- **Git**: Quản lý phiên bản code

### Development & Experimentation
- **Jupyter Notebooks**: Interactive development và experimentation
- **Python**: Ngôn ngữ lập trình chính

### ML Frameworks
- **scikit-learn**: Traditional ML algorithms
- **TensorFlow / PyTorch**: Deep learning frameworks
- **XGBoost / LightGBM**: Gradient boosting frameworks

### Model Management
- **MLflow**: Model tracking và registry
  - Experiment tracking
  - Model registry
  - Model serving

### Workflow Orchestration
- **Apache Airflow**: Workflow orchestration và scheduling

### API & Serving
- **FastAPI**: High-performance API framework
- **Docker**: Containerization
- **Kubernetes**: Container orchestration

### CI/CD
- **GitHub Actions / GitLab CI / Jenkins**: Continuous Integration và Deployment

### Monitoring
- **Prometheus**: Metrics collection và storage
- **Grafana**: Visualization và dashboards
- **Custom monitoring tools**: Model-specific monitoring

## 🔄 Multi-Model Management

### Model Catalog

File `config/model_catalog.yaml` quản lý tất cả 10 models:

```yaml
models:
  risk_assessment:
    name: "Risk Assessment Model"
    stage: "underwriting"
    status: "production"
    version: "v1.0.0"
    dependencies: []
```

### Training Models

```bash
# Train một model cụ thể
./scripts/train_model.sh risk_assessment

# Train tất cả models trong một stage
./scripts/train_stage.sh underwriting
```

### Multi-Model API

```bash
# List tất cả models
GET /api/v1/models

# Predict với một model
POST /api/v1/models/{model_id}/predict

# Predict với workflow end-to-end
POST /api/v1/workflows/insurance_underwriting_workflow/predict
```

📖 **Xem hướng dẫn chi tiết**: [Multi-Model Guide](docs/MULTI_MODEL_GUIDE.md)

## 🚀 Hướng dẫn sử dụng

### 1. Setup môi trường

```bash
# Clone repository
git clone https://github.com/DKledx/template-project-MLOps.git
cd template-project-MLOps

# Tạo virtual environment
python -m venv venv
source venv/bin/activate  # Trên Windows: venv\Scripts\activate

# Cài đặt dependencies (chạy từ thư mục gốc repo)
pip install -r requirements.txt
# Hoặc cài package để import từ src.*: pip install -e .

# Setup DVC
dvc init
dvc remote add -d storage <your-storage-path>

# Setup MLflow
mlflow ui --backend-store-uri sqlite:///mlflow.db
```

### 2. Training Model

```bash
# Chạy training với MLflow tracking
python src/training/trainer.py --config config/training_config.yaml

# Hoặc sử dụng script
./scripts/train.sh

# Xem kết quả trên MLflow UI
mlflow ui
```

### 3. Deploy Model

```bash
# Build Docker image
docker build -f docker/Dockerfile.serving -t ml-model-serving:latest .

# Chạy locally với Docker
docker run -p 8000:8000 ml-model-serving:latest

# Hoặc deploy lên Kubernetes
kubectl apply -f k8s/
```

### 4. Monitor Model

**Chạy local (API + MLflow):**

```bash
# Từ thư mục gốc repo
docker-compose -f docker/docker-compose.yml up -d
# API: http://localhost:8000 | MLflow: http://localhost:5000
```

**Monitoring (Prometheus / Grafana):** Cấu hình mẫu nằm trong `monitoring/` (Prometheus, Grafana dashboards, alerts). Khi triển khai production, tích hợp với stack monitoring của bạn (ví dụ Prometheus Operator, Grafana Cloud).

## 🔄 Workflow MLOps

### End-to-End Flow

1. **Data Ingestion**
   - Data từ các nguồn khác nhau được đưa vào data pipeline
   - Data được xử lý và chuẩn hóa

2. **Data Versioning**
   - Dữ liệu được version bằng DVC
   - Đảm bảo reproducibility

3. **Experimentation**
   - Data scientists thử nghiệm với Jupyter notebooks
   - Phát triển training code

4. **Code Versioning**
   - Code được commit vào Git
   - CI/CD pipeline được trigger

5. **Model Training**
   - Training được orchestrate bởi Airflow
   - Model được track bằng MLflow
   - Model được đăng ký vào Model Registry

6. **Model Deployment**
   - Serving code được containerize với Docker
   - Deploy lên Kubernetes cluster
   - Expose qua FastAPI endpoints

7. **Monitoring**
   - Model performance được monitor
   - Service health được track
   - Alerts được trigger khi có vấn đề

8. **Feedback Loop**
   - Insights từ monitoring trigger retraining
   - Vòng lặp liên tục cải thiện model

### Best Practices

- ✅ **Version Control**: Tất cả code, data, và model đều được version
- ✅ **Reproducibility**: Đảm bảo có thể reproduce lại experiments
- ✅ **Automation**: Tự động hóa các quy trình lặp lại
- ✅ **Testing**: Comprehensive testing ở mọi giai đoạn
- ✅ **Monitoring**: Continuous monitoring model và service
- ✅ **Documentation**: Tài liệu đầy đủ và cập nhật
- ✅ **Security**: Bảo mật data và model
- ✅ **Scalability**: Thiết kế để scale khi cần

## 📝 License

[Thêm license của bạn ở đây]

## 🤝 Contributing

[Thêm hướng dẫn contributing nếu cần]. CI: bước upload coverage (Codecov) là tùy chọn; set secret `CODECOV_TOKEN` nếu muốn báo cáo coverage.

## 📧 Contact

[Thêm thông tin liên hệ nếu cần]

---

**Lưu ý**: Đây là template project, dùng làm **tham khảo F88 2026 – Quản lý mô hình rủi ro** và **tham chiếu giá trị trong Core Lending Lumina OS**. Hãy customize theo nhu cầu cụ thể của dự án bạn.

