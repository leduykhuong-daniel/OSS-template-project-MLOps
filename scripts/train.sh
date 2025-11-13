#!/bin/bash

# Training script for MLOps template project

set -e

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Set default config path
CONFIG_PATH="${1:-config/training_config.yaml}"

echo "Starting model training..."
echo "Using configuration: $CONFIG_PATH"

# Run training
python -m src.training.trainer \
    --config "$CONFIG_PATH"

echo "Training completed successfully!"

