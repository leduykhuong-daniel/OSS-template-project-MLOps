#!/bin/bash

# Script to train a specific model

set -e

# Check if model_id is provided
if [ -z "$1" ]; then
    echo "Usage: $0 <model_id> [config_overrides]"
    echo "Example: $0 credit_scoring"
    exit 1
fi

MODEL_ID=$1
CONFIG_OVERRIDE=${2:-""}

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

echo "Training model: $MODEL_ID"

# Run training
python -c "
from src.training.multi_model_trainer import MultiModelTrainer
import sys

trainer = MultiModelTrainer()
try:
    metrics = trainer.train_model('$MODEL_ID')
    print(f'Model $MODEL_ID trained successfully')
    sys.exit(0)
except Exception as e:
    print(f'Training failed: {str(e)}')
    sys.exit(1)
"

echo "Training completed!"

