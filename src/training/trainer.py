"""Model training logic."""

import mlflow
import mlflow.sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import logging
from pathlib import Path
from typing import Dict, Any, Optional, Union
import joblib

logger = logging.getLogger(__name__)


class ModelTrainer:
    """Trainer for machine learning models."""
    
    def __init__(self, model_type: str = "random_forest", **model_params):
        """
        Initialize trainer.
        
        Args:
            model_type: Type of model to train
            **model_params: Additional parameters for the model
        """
        self.model_type = model_type
        self.model_params = model_params
        self.model = None
        
    def _create_model(self):
        """Create model instance based on model_type."""
        if self.model_type == "random_forest":
            self.model = RandomForestClassifier(**self.model_params)
        else:
            raise ValueError(f"Unsupported model type: {self.model_type}")
        
    def train(self, X_train, y_train, X_val=None, y_val=None):
        """
        Train the model.
        
        Args:
            X_train: Training features
            y_train: Training labels
            X_val: Validation features (optional)
            y_val: Validation labels (optional)
        """
        logger.info(f"Training {self.model_type} model...")
        
        self._create_model()
        
        # Start MLflow run
        with mlflow.start_run():
            # Log parameters
            mlflow.log_params({
                "model_type": self.model_type,
                **self.model_params
            })
            
            # Train model
            self.model.fit(X_train, y_train)
            
            # Evaluate on training set
            train_pred = self.model.predict(X_train)
            train_accuracy = accuracy_score(y_train, train_pred)
            train_f1 = f1_score(y_train, train_pred, average='weighted')
            
            mlflow.log_metrics({
                "train_accuracy": train_accuracy,
                "train_f1": train_f1
            })
            
            # Evaluate on validation set if provided
            if X_val is not None and y_val is not None:
                val_pred = self.model.predict(X_val)
                val_accuracy = accuracy_score(y_val, val_pred)
                val_f1 = f1_score(y_val, val_pred, average='weighted')
                
                mlflow.log_metrics({
                    "val_accuracy": val_accuracy,
                    "val_f1": val_f1
                })
            
            # Log model
            mlflow.sklearn.log_model(self.model, "model")
            
            logger.info("Model training completed")
    
    def save_model(self, file_path: Union[str, Path]):
        """Save trained model to file."""
        if self.model is None:
            raise ValueError("Model has not been trained yet")
        
        file_path = Path(file_path)
        joblib.dump(self.model, file_path)
        logger.info(f"Model saved to {file_path}")
    
    def load_model(self, file_path: Union[str, Path]):
        """Load model from file."""
        file_path = Path(file_path)
        self.model = joblib.load(file_path)
        logger.info(f"Model loaded from {file_path}")

