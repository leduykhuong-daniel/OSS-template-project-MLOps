#!/bin/bash

# Script to list all models in the catalog

set -e

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

echo "Listing all models in catalog..."
echo ""

python -c "
from src.common.model_registry import ModelRegistry
import json

registry = ModelRegistry()

print('=' * 60)
print('MODEL CATALOG')
print('=' * 60)
print(f'Total models: {len(registry.models)}')
print('')

# List by stage
stages = set(model.stage for model in registry.models.values())
for stage in sorted(stages):
    models = registry.get_models_by_stage(stage)
    print(f'\nStage: {stage.upper()} ({len(models)} models)')
    print('-' * 60)
    for model in models:
        print(f'  [{model.model_id:30s}] {model.name}')
        print(f'    Status: {model.status:12s} | Type: {model.model_type:15s} | Version: {model.version}')
        if model.dependencies:
            print(f'    Dependencies: {", ".join(model.dependencies)}')
        print('')

print('=' * 60)
print('PRODUCTION MODELS')
print('=' * 60)
production = registry.get_production_models()
for model in production:
    print(f'  - {model.model_id}: {model.name}')
"

echo ""
echo "Done!"

