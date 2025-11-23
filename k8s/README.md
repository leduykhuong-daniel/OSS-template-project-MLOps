# Kubernetes (`k8s/`)

## Vai trò

Thư mục này chứa Kubernetes manifests để deploy models lên Kubernetes cluster, hỗ trợ scaling, load balancing, và high availability.

## Files

### `deployment.yaml`
- **Chức năng**: Deployment configuration cho model serving
- **Contents**:
  - Replicas configuration
  - Container specifications
  - Resource limits
  - Health checks
  - Environment variables

### `service.yaml`
- **Chức năng**: Service để expose deployment
- **Type**: ClusterIP (internal) hoặc LoadBalancer (external)
- **Ports**: HTTP port mapping

### `configmap.yaml`
- **Chức năng**: Configuration data cho application
- **Contents**: Serving configuration, model paths, etc.

### `ingress.yaml`
- **Chức năng**: Ingress để route external traffic
- **Features**: SSL termination, path-based routing

## Guidelines

### 1. Deployment

**Apply manifests**:
```bash
kubectl apply -f k8s/
```

**Apply specific file**:
```bash
kubectl apply -f k8s/deployment.yaml
```

**Check status**:
```bash
kubectl get deployments
kubectl get pods
kubectl get services
```

### 2. Configuration

**Update replicas**:
```yaml
spec:
  replicas: 5  # Scale to 5 replicas
```

**Update image**:
```yaml
spec:
  template:
    spec:
      containers:
      - image: mlops-api:v1.1.0  # New version
```

**Update resources**:
```yaml
resources:
  requests:
    memory: "512Mi"
    cpu: "500m"
  limits:
    memory: "1Gi"
    cpu: "1000m"
```

### 3. Scaling

**Manual scaling**:
```bash
kubectl scale deployment mlops-model-serving --replicas=5
```

**Auto-scaling**:
```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: mlops-api-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: mlops-model-serving
  minReplicas: 3
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
```

### 4. Health Checks

**Liveness probe**:
```yaml
livenessProbe:
  httpGet:
    path: /api/v1/health
    port: 8000
  initialDelaySeconds: 30
  periodSeconds: 10
```

**Readiness probe**:
```yaml
readinessProbe:
  httpGet:
    path: /api/v1/health
    port: 8000
  initialDelaySeconds: 10
  periodSeconds: 5
```

### 5. Best Practices

**Resource Management**:
- Set appropriate requests và limits
- Monitor resource usage
- Use resource quotas
- Plan for scaling

**Security**:
- Use secrets cho sensitive data
- Implement network policies
- Use RBAC
- Scan images

**High Availability**:
- Multiple replicas
- Pod anti-affinity
- Multi-zone deployment
- Health checks

## Deployment Workflow

### 1. Build và Push Image
```bash
docker build -f docker/Dockerfile.serving -t mlops-api:v1.0.0 .
docker tag mlops-api:v1.0.0 registry.example.com/mlops-api:v1.0.0
docker push registry.example.com/mlops-api:v1.0.0
```

### 2. Update Deployment
```bash
# Update image trong deployment.yaml
kubectl apply -f k8s/deployment.yaml

# Hoặc update trực tiếp
kubectl set image deployment/mlops-model-serving \
  mlops-api=registry.example.com/mlops-api:v1.0.0
```

### 3. Rolling Update
```bash
kubectl rollout status deployment/mlops-model-serving
kubectl rollout history deployment/mlops-model-serving
kubectl rollout undo deployment/mlops-model-serving  # Rollback
```

## Monitoring

**View logs**:
```bash
kubectl logs -f deployment/mlops-model-serving
```

**View metrics**:
```bash
kubectl top pods
kubectl top nodes
```

**Describe resources**:
```bash
kubectl describe deployment mlops-model-serving
kubectl describe pod <pod-name>
```

## Troubleshooting

### Pods not starting
- Check pod logs
- Verify image exists
- Check resource limits
- Review events: `kubectl get events`

### Service not accessible
- Check service endpoints
- Verify ingress configuration
- Check network policies
- Review service logs

### Performance issues
- Check resource usage
- Review pod metrics
- Optimize resource limits
- Consider scaling

## Dependencies

- **Kubernetes cluster**: Running K8s cluster
- **kubectl**: Kubernetes CLI
- **Docker registry**: Image registry
- **Ingress controller**: Nginx, Traefik, etc.

