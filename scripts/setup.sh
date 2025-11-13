#!/bin/bash

# Setup script for MLOps template project

set -e

echo "Setting up MLOps template project..."

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Initialize DVC (if not already initialized)
if [ ! -d ".dvc" ]; then
    echo "Initializing DVC..."
    dvc init
fi

# Create necessary directories
echo "Creating directories..."
mkdir -p data/raw data/processed
mkdir -p models
mkdir -p mlruns
mkdir -p logs

echo "Setup completed successfully!"
echo ""
echo "To activate the virtual environment, run:"
echo "  source venv/bin/activate"

