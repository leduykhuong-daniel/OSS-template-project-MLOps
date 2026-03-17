# OSS Template Project MLOps

Template MLOps (Machine Learning Operations) mã nguồn mở, kiến trúc end-to-end từ training, deployment đến monitoring. Dành cho **cộng đồng học và thực hành MLOps** — đặc biệt hướng tới người dùng Việt Nam từ mới bắt đầu đến sử dụng thành thạo.

**Tác giả & training:** [Le Duy Khuong](https://leduykhuong.com) · [Portfolio & bài viết](https://leduykhuong.com/portfolio) · [Blog](https://leduykhuong.com/blog)

## 📋 Mục lục

- [Tổng quan](#-tổng-quan)
- [Tính năng Multi-Model](#-tính-năng-multi-model)
- [Kiến trúc MLOps](#-kiến-trúc-mlops)
- [Cấu trúc dự án](#-cấu-trúc-dự-án)
- [Công nghệ sử dụng](#-công-nghệ-sử-dụng)
- [Hướng dẫn sử dụng](#-hướng-dẫn-sử-dụng)
- [Multi-Model Management](#-multi-model-management)
- [Workflow MLOps](#-workflow-mlops)
- [License & Đóng góp](#-license--đóng-góp)

## 🎯 Tổng quan

Template này cung cấp một kiến trúc MLOps hoàn chỉnh, tuân theo best practices trong ngành, giúp bạn:

- Học và thực hành **training → deployment → monitoring** trên một codebase thống nhất.
- Làm quen **multi-model** (nhiều model trong một dự án), model catalog, registry và API serving.
- Tích hợp **CI/CD** (GitHub Actions), **Airflow**, **MLflow**, **Docker**, **Kubernetes** với cấu hình mẫu.

Kiến trúc chia thành 3 giai đoạn:

- **Training**: Phát triển, training và đánh giá model
- **Deployment**: Đóng gói và triển khai model lên production
- **Monitoring**: Giám sát model và service trong môi trường production

## ⭐ Tính năng Multi-Model

Template hỗ trợ **quản lý nhiều ML models trong một dự án**, phù hợp cho:

- Dự án có nhiều model ở các giai đoạn khác nhau (vd. underwriting, pricing, claims).
- Workflow có dependencies giữa các model.
- Lifecycle đồng nhất: versioning, staging, serving qua một API.

### Tính năng chính

✅ **Model Catalog**: Quản lý tập trung trong `config/model_catalog.yaml`  
✅ **Model Registry**: Lifecycle, versioning, dependencies  
✅ **Multi-Model API**: Serving nhiều model với routing theo `model_id`  
✅ **Workflow Support**: Định nghĩa và chạy workflow end-to-end  
✅ **Per-Model Config**: Mỗi model có config riêng trong `config/models/`  
✅ **Stage-based Organization**: Tổ chức theo giai đoạn nghiệp vụ  
✅ **Dependency Management**: Tự động xử lý thứ tự train/deploy theo dependency  

📖 Chi tiết: [Multi-Model Guide](docs/MULTI_MODEL_GUIDE.md)

## 🏗️ Kiến trúc MLOps

![MLOps Architecture](docs/MLOps%20architecture.jpeg)

*Kiến trúc end-to-end: Training → Deployment → Monitoring*

### 1. Training Phase

- **Data**: Data versioning (DVC), training data chuẩn hóa.
- **Experimentation**: Jupyter notebooks, training code (Python).
- **CI/CD**: Git, GitHub Actions (tests, training pipeline).
- **Training & Evaluation**: Trainer, evaluator, cross-validation.
- **Orchestration**: Apache Airflow DAGs.
- **Tracking**: MLflow (experiments, model registry, staging).

### 2. Deployment Phase

- **Serving code**: FastAPI, load model từ registry, preprocessing/postprocessing.
- **Containerization**: Docker (training + serving images).
- **API**: REST endpoints, health check, docs.
- **Orchestration**: Kubernetes (deployment, service, configmap, ingress).

### 3. Monitoring Phase

- **Model monitoring**: Accuracy, drift, latency, throughput.
- **Service monitoring**: Response time, error rate, resource usage.
- **Feedback loop**: Từ monitoring quay lại experimentation / retraining.

## 📁 Cấu trúc dự án

```
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── requirements.txt
├── setup.py
├── data/
├── notebooks/
├── src/
│   ├── training/
│   ├── serving/
│   └── common/
├── models/
├── airflow/dags/
├── docker/
├── k8s/
├── monitoring/
├── tests/
├── scripts/
├── .github/workflows/
├── docs/
└── config/
    ├── model_catalog.yaml
    └── models/
```

## 🛠️ Công nghệ sử dụng

- **Data & versioning**: DVC, Git  
- **Development**: Jupyter, Python  
- **ML**: scikit-learn, TensorFlow/PyTorch, XGBoost/LightGBM  
- **Model management**: MLflow  
- **Orchestration**: Apache Airflow  
- **API & serving**: FastAPI, Docker, Kubernetes  
- **CI/CD**: GitHub Actions  
- **Monitoring**: Prometheus, Grafana (cấu hình mẫu trong `monitoring/`)

## 🚀 Hướng dẫn sử dụng

### 1. Clone và setup

```bash
git clone https://github.com/leduykhuong-daniel/OSS-template-project-MLOps.git
cd OSS-template-project-MLOps

python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

pip install -r requirements.txt
# Hoặc: pip install -e .

# Tùy chọn: DVC, MLflow
dvc init
mlflow ui --backend-store-uri sqlite:///mlflow.db
```

### 2. Training

```bash
python src/training/trainer.py --config config/training_config.yaml
# hoặc
./scripts/train.sh
mlflow ui
```

### 3. Deploy

```bash
docker build -f docker/Dockerfile.serving -t ml-model-serving:latest .
docker run -p 8000:8000 ml-model-serving:latest

# Hoặc Kubernetes
kubectl apply -f k8s/
```

### 4. Chạy local (API + MLflow)

```bash
docker-compose -f docker/docker-compose.yml up -d
# API: http://localhost:8000 | MLflow: http://localhost:5000
```

## 🔄 Multi-Model Management

- **Catalog**: `config/model_catalog.yaml` — khai báo models, stage, dependencies.
- **Train từng model**: `./scripts/train_model.sh <model_id>`
- **API**: `GET /api/v1/models`, `POST /api/v1/models/{model_id}/predict`

Chi tiết: [Multi-Model Guide](docs/MULTI_MODEL_GUIDE.md)

## 🔄 Workflow MLOps

1. Data ingestion → versioning (DVC)  
2. Experimentation (notebooks, code)  
3. Code versioning + CI/CD  
4. Model training (Airflow, MLflow)  
5. Model deployment (Docker, K8s, FastAPI)  
6. Monitoring → feedback → retraining  

Best practices: version control, reproducibility, automation, testing, monitoring, documentation.

## 📝 License & Đóng góp

- **License**: [MIT](LICENSE) — sử dụng, chỉnh sửa, phân phối tự do; giữ notice bản quyền.
- **Đóng góp**: Xem [CONTRIBUTING.md](CONTRIBUTING.md). Mọi người đều có thể mở Issue và Pull Request.
- **Code of Conduct**: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## 📧 Liên hệ

- **Blog & portfolio**: [leduykhuong.com](https://leduykhuong.com)  
- **GitHub**: [leduykhuong-daniel](https://github.com/leduykhuong-daniel)

---

Template này nằm trong bộ dự án open source training của [Le Duy Khuong](https://leduykhuong.com/portfolio) — hướng tới cộng đồng kỹ thuật Việt Nam từ mới bắt đầu đến thành thạo. Hãy tùy biến theo nhu cầu học tập và dự án của bạn.
