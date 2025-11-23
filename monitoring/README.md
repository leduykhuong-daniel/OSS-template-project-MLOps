# Monitoring (`monitoring/`)

## Vai trò

Thư mục này chứa configurations cho monitoring và alerting system, bao gồm Prometheus metrics collection, Grafana dashboards, và alerting rules.

## Cấu trúc

```
monitoring/
├── prometheus/
│   └── prometheus.yml      # Prometheus configuration
├── grafana/
│   └── dashboards/         # Grafana dashboard definitions
└── alerts/
    └── alerts.yml          # Alerting rules
```

## Components

### Prometheus (`prometheus/`)
- **Chức năng**: Metrics collection và storage
- **Config**: `prometheus.yml`
- **Features**:
  - Scrape metrics từ services
  - Store time-series data
  - Query metrics với PromQL

### Grafana (`grafana/`)
- **Chức năng**: Visualization và dashboards
- **Dashboards**: JSON definitions trong `dashboards/`
- **Features**:
  - Model performance dashboards
  - Service health dashboards
  - Custom visualizations

### Alerts (`alerts/`)
- **Chức năng**: Alerting rules
- **Config**: `alerts.yml`
- **Alerts**:
  - High error rates
  - High latency
  - Model drift
  - Service downtime

## Guidelines

### 1. Prometheus Configuration

**Scrape Config**:
```yaml
scrape_configs:
  - job_name: 'mlops-api'
    static_configs:
      - targets: ['localhost:8000']
    metrics_path: '/metrics'
```

**Service Discovery**:
```yaml
scrape_configs:
  - job_name: 'kubernetes-pods'
    kubernetes_sd_configs:
      - role: pod
```

### 2. Metrics

**Model Metrics**:
- Prediction latency
- Request count
- Error rate
- Model accuracy (nếu có)

**Service Metrics**:
- CPU usage
- Memory usage
- Network traffic
- Response times

**Custom Metrics**:
```python
from prometheus_client import Counter, Histogram

request_count = Counter('api_requests_total', 'Total requests')
request_latency = Histogram('api_request_duration_seconds', 'Request latency')
```

### 3. Grafana Dashboards

**Dashboard Structure**:
```json
{
  "dashboard": {
    "title": "MLOps Model Serving",
    "panels": [
      {
        "title": "Request Rate",
        "targets": [
          {
            "expr": "rate(api_requests_total[5m])"
          }
        ]
      }
    ]
  }
}
```

**Common Dashboards**:
- Model performance dashboard
- Service health dashboard
- Error rate dashboard
- Resource usage dashboard

### 4. Alerting Rules

**Alert Definition**:
```yaml
groups:
  - name: mlops_alerts
    rules:
      - alert: HighErrorRate
        expr: rate(http_requests_total{status=~"5.."}[5m]) > 0.05
        for: 5m
        labels:
          severity: critical
        annotations:
          summary: "High error rate detected"
```

**Alert Types**:
- **High Error Rate**: > 5% errors
- **High Latency**: P95 > 1 second
- **Model Drift**: Drift score > threshold
- **Service Down**: Health check fails

### 5. Best Practices

**Metrics Collection**:
- Collect relevant metrics
- Use appropriate metric types
- Label metrics properly
- Avoid high cardinality

**Dashboard Design**:
- Keep dashboards focused
- Use appropriate visualizations
- Include time ranges
- Add annotations

**Alerting**:
- Set appropriate thresholds
- Avoid alert fatigue
- Use alert grouping
- Test alerting rules

## Setup

### Prometheus
```bash
# Run Prometheus
docker run -d \
  -p 9090:9090 \
  -v $(pwd)/monitoring/prometheus:/etc/prometheus \
  prom/prometheus
```

### Grafana
```bash
# Run Grafana
docker run -d \
  -p 3000:3000 \
  -v $(pwd)/monitoring/grafana/dashboards:/var/lib/grafana/dashboards \
  grafana/grafana
```

### Alertmanager
```bash
# Run Alertmanager
docker run -d \
  -p 9093:9093 \
  -v $(pwd)/monitoring/alerts:/etc/alertmanager \
  prom/alertmanager
```

## Monitoring Workflow

### 1. Metrics Collection
- Services expose `/metrics` endpoint
- Prometheus scrapes metrics
- Metrics stored in time-series database

### 2. Visualization
- Grafana connects to Prometheus
- Dashboards visualize metrics
- Real-time monitoring

### 3. Alerting
- Prometheus evaluates alert rules
- Alerts sent to Alertmanager
- Notifications via email, Slack, etc.

## Dependencies

- **Prometheus**: Metrics collection
- **Grafana**: Visualization
- **Alertmanager**: Alert handling
- **prometheus-client**: Python client library

## Troubleshooting

### Metrics not appearing
- Check Prometheus targets
- Verify `/metrics` endpoint
- Check scrape configuration
- Review Prometheus logs

### Dashboards not loading
- Verify Grafana data source
- Check dashboard JSON syntax
- Review Grafana logs
- Test queries manually

### Alerts not firing
- Verify alert rules syntax
- Check alert conditions
- Review Alertmanager config
- Test alert rules

