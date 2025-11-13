"""Multi-model trainer for training multiple models."""

import logging
from pathlib import Path
from typing import List, Optional, Dict, Any
import yaml

from src.common.model_registry import ModelRegistry, ModelMetadata
from src.training.trainer import ModelTrainer
from src.training.data_loader import load_data, split_data
from src.training.preprocessor import DataPreprocessor
from src.training.evaluator import evaluate_model, print_evaluation_report
import mlflow

logger = logging.getLogger(__name__)


class MultiModelTrainer:
    """Trainer for managing training of multiple models."""
    
    def __init__(self, catalog_path: str = "config/model_catalog.yaml"):
        """
        Initialize multi-model trainer.
        
        Args:
            catalog_path: Path to model catalog
        """
        self.registry = ModelRegistry(catalog_path)
    
    def train_model(self, model_id: str, config_override: Optional[Dict[str, Any]] = None):
        """
        Train a specific model.
        
        Args:
            model_id: Model identifier
            config_override: Optional config overrides
        """
        model_metadata = self.registry.get_model(model_id)
        if not model_metadata:
            raise ValueError(f"Model not found: {model_id}")
        
        logger.info(f"Training model: {model_id} - {model_metadata.name}")
        
        # Load model-specific config
        config_path = self.registry.get_model_config_path(model_id)
        if not config_path or not config_path.exists():
            raise FileNotFoundError(f"Config file not found: {config_path}")
        
        with open(config_path, 'r') as f:
            config = yaml.safe_load(f)
        
        # Apply overrides
        if config_override:
            config.update(config_override)
        
        # Set MLflow experiment
        mlflow.set_tracking_uri(config['mlflow']['tracking_uri'])
        mlflow.set_experiment(model_metadata.mlflow_experiment)
        
        # Load data
        train_data_path = Path(config['data']['train_data_path'])
        if not train_data_path.exists():
            raise FileNotFoundError(f"Training data not found: {train_data_path}")
        
        df = load_data(train_data_path)
        
        # Split data
        X_train, X_test, y_train, y_test = split_data(
            df,
            config['data']['target_column'],
            test_size=config['training']['test_size'],
            random_state=config['training']['random_state']
        )
        
        # Preprocessing
        preprocessor = DataPreprocessor()
        categorical_cols = config['preprocessing'].get('categorical_columns', [])
        preprocessor.fit(X_train, categorical_cols)
        X_train_processed = preprocessor.transform(X_train)
        X_test_processed = preprocessor.transform(X_test)
        
        # Training
        model_config = config['model_config']
        trainer = ModelTrainer(
            model_type=model_config['type'],
            **model_config.get('parameters', {})
        )
        
        trainer.train(X_train_processed, y_train, X_test_processed, y_test)
        
        # Evaluation
        metrics = evaluate_model(trainer.model, X_test_processed, y_test)
        print_evaluation_report(metrics)
        
        # Save model and preprocessor
        model_path = Path(config['output']['model_path'])
        preprocessor_path = Path(config['output']['preprocessor_path'])
        
        model_path.parent.mkdir(parents=True, exist_ok=True)
        preprocessor_path.parent.mkdir(parents=True, exist_ok=True)
        
        trainer.save_model(str(model_path))
        preprocessor.save(str(preprocessor_path))
        
        logger.info(f"Model {model_id} trained and saved successfully")
        
        return metrics
    
    def train_models_by_stage(self, stage: str):
        """
        Train all models in a specific stage.
        
        Args:
            stage: Stage name
        """
        models = self.registry.get_models_by_stage(stage)
        logger.info(f"Training {len(models)} models in stage: {stage}")
        
        results = {}
        for model in models:
            try:
                metrics = self.train_model(model.model_id)
                results[model.model_id] = {"status": "success", "metrics": metrics}
            except Exception as e:
                logger.error(f"Failed to train model {model.model_id}: {str(e)}")
                results[model.model_id] = {"status": "failed", "error": str(e)}
        
        return results
    
    def train_workflow_models(self, workflow_name: str):
        """
        Train all models in a workflow.
        
        Args:
            workflow_name: Workflow name
        """
        models = self.registry.get_workflow_models(workflow_name)
        logger.info(f"Training {len(models)} models in workflow: {workflow_name}")
        
        results = {}
        for model in models:
            try:
                metrics = self.train_model(model.model_id)
                results[model.model_id] = {"status": "success", "metrics": metrics}
            except Exception as e:
                logger.error(f"Failed to train model {model.model_id}: {str(e)}")
                results[model.model_id] = {"status": "failed", "error": str(e)}
        
        return results
    
    def train_all_production_models(self):
        """Train all production models."""
        models = self.registry.get_production_models()
        logger.info(f"Training {len(models)} production models")
        
        results = {}
        for model in models:
            try:
                metrics = self.train_model(model.model_id)
                results[model.model_id] = {"status": "success", "metrics": metrics}
            except Exception as e:
                logger.error(f"Failed to train model {model.model_id}: {str(e)}")
                results[model.model_id] = {"status": "failed", "error": str(e)}
        
        return results

