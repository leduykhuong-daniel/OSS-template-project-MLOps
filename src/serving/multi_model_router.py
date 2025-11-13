"""Multi-model router for serving multiple models."""

import logging
from typing import Dict, Optional, List, Any
from pathlib import Path

from src.serving.predictor import ModelPredictor
from src.common.model_registry import ModelRegistry, ModelMetadata

logger = logging.getLogger(__name__)


class MultiModelRouter:
    """Router for managing and serving multiple models."""
    
    def __init__(self, catalog_path: str = "config/model_catalog.yaml"):
        """
        Initialize multi-model router.
        
        Args:
            catalog_path: Path to model catalog
        """
        self.registry = ModelRegistry(catalog_path)
        self.predictors: Dict[str, ModelPredictor] = {}
        self._load_production_models()
    
    def _load_production_models(self):
        """Load all production models."""
        production_models = self.registry.get_production_models()
        
        for model in production_models:
            try:
                self.load_model(model.model_id)
                logger.info(f"Loaded production model: {model.model_id}")
            except Exception as e:
                logger.error(f"Failed to load model {model.model_id}: {str(e)}")
    
    def load_model(self, model_id: str, version: Optional[str] = None):
        """
        Load a specific model.
        
        Args:
            model_id: Model identifier
            version: Model version (defaults to current version)
        """
        model_metadata = self.registry.get_model(model_id)
        if not model_metadata:
            raise ValueError(f"Model not found: {model_id}")
        
        model_path = self.registry.get_model_path(model_id, version)
        
        if not model_path.exists():
            raise FileNotFoundError(f"Model file not found: {model_path}")
        
        predictor = ModelPredictor(str(model_path))
        self.predictors[model_id] = predictor
        
        logger.info(f"Loaded model {model_id} from {model_path}")
    
    def unload_model(self, model_id: str):
        """
        Unload a model from memory.
        
        Args:
            model_id: Model identifier
        """
        if model_id in self.predictors:
            del self.predictors[model_id]
            logger.info(f"Unloaded model: {model_id}")
    
    def predict(self, model_id: str, features: List[float]) -> tuple:
        """
        Make prediction using a specific model.
        
        Args:
            model_id: Model identifier
            features: Input features
            
        Returns:
            Tuple of (prediction, probabilities)
        """
        if model_id not in self.predictors:
            # Try to load model
            self.load_model(model_id)
        
        predictor = self.predictors[model_id]
        return predictor.predict(features)
    
    def predict_batch(self, model_id: str, features_list: List[List[float]]) -> List[tuple]:
        """
        Make batch predictions.
        
        Args:
            model_id: Model identifier
            features_list: List of feature vectors
            
        Returns:
            List of (prediction, probabilities) tuples
        """
        if model_id not in self.predictors:
            self.load_model(model_id)
        
        predictor = self.predictors[model_id]
        results = []
        
        for features in features_list:
            prediction, probabilities = predictor.predict(features)
            results.append((prediction, probabilities))
        
        return results
    
    def is_model_loaded(self, model_id: str) -> bool:
        """Check if model is loaded."""
        return model_id in self.predictors
    
    def get_loaded_models(self) -> List[str]:
        """Get list of loaded model IDs."""
        return list(self.predictors.keys())
    
    def get_model_info(self, model_id: str) -> Optional[Dict[str, Any]]:
        """
        Get model information.
        
        Args:
            model_id: Model identifier
            
        Returns:
            Model information dictionary
        """
        model_metadata = self.registry.get_model(model_id)
        if not model_metadata:
            return None
        
        info = model_metadata.to_dict()
        info['loaded'] = self.is_model_loaded(model_id)
        
        if model_id in self.predictors:
            predictor = self.predictors[model_id]
            info['model_version'] = predictor.get_model_version()
        
        return info
    
    def get_all_models_info(self) -> Dict[str, Dict[str, Any]]:
        """Get information for all models."""
        return {
            model_id: self.get_model_info(model_id)
            for model_id in self.registry.models.keys()
        }
    
    def reload_model(self, model_id: str, version: Optional[str] = None):
        """
        Reload a model (useful for model updates).
        
        Args:
            model_id: Model identifier
            version: New version to load
        """
        self.unload_model(model_id)
        self.load_model(model_id, version)
        logger.info(f"Reloaded model {model_id}")

