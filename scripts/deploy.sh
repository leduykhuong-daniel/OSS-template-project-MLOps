#!/bin/bash

# Deployment script for MLOps template project

set -e

# Configuration
IMAGE_NAME="${IMAGE_NAME:-mlops-model-serving}"
IMAGE_TAG="${IMAGE_TAG:-latest}"
K8S_NAMESPACE="${K8S_NAMESPACE:-mlops}"

echo "Deploying MLOps model serving..."

# Build Docker image
echo "Building Docker image..."
docker build -f docker/Dockerfile.serving -t "$IMAGE_NAME:$IMAGE_TAG" .

# Push to registry (if REGISTRY is set)
if [ -n "$REGISTRY" ]; then
    echo "Pushing to registry: $REGISTRY"
    docker tag "$IMAGE_NAME:$IMAGE_TAG" "$REGISTRY/$IMAGE_NAME:$IMAGE_TAG"
    docker push "$REGISTRY/$IMAGE_NAME:$IMAGE_TAG"
fi

# Deploy to Kubernetes (if KUBECONFIG is set)
if [ -n "$KUBECONFIG" ]; then
    echo "Deploying to Kubernetes..."
    kubectl apply -f k8s/ -n "$K8S_NAMESPACE"
fi

echo "Deployment completed successfully!"

