#!/bin/bash

# Script to train all models in a specific stage

set -e

# Check if stage is provided
if [ -z "$1" ]; then
    echo "Usage: $0 <stage>"
    echo "Example: $0 underwriting"
    echo "Available stages: underwriting, verification, pricing, risk_assessment, marketing, monitoring, collection, analytics"
    exit 1
fi

STAGE=$1

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

echo "Training all models in stage: $STAGE"

# Run training
python -c "
from src.training.multi_model_trainer import MultiModelTrainer
import json

trainer = MultiModelTrainer()
results = trainer.train_models_by_stage('$STAGE')
print(json.dumps(results, indent=2))
"

echo "Stage training completed!"

