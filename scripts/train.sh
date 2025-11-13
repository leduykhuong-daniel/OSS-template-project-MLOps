#!/bin/bash

# Training script for MLOps template project
# Supports both single model (legacy) and multi-model training

set -e

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Check if model_id is provided (multi-model mode)
if [ -n "$1" ] && [ "$1" != "--config" ]; then
    # Multi-model mode
    MODEL_ID=$1
    echo "Training model: $MODEL_ID"
    ./scripts/train_model.sh "$MODEL_ID"
else
    # Legacy single model mode
    CONFIG_PATH="${2:-config/training_config.yaml}"
    
    echo "Starting model training (legacy mode)..."
    echo "Using configuration: $CONFIG_PATH"
    
    # Run training
    python -m src.training.trainer \
        --config "$CONFIG_PATH"
    
    echo "Training completed successfully!"
fi

