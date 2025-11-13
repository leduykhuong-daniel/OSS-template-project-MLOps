"""Model prediction logic for serving."""

import logging
from pathlib import Path
from typing import List, Optional, Tuple, Any
import joblib
import numpy as np

logger = logging.getLogger(__name__)


class ModelPredictor:
    """Predictor for making model predictions."""
    
    def __init__(self, model_path: Optional[str] = None):
        """
        Initialize predictor.
        
        Args:
            model_path: Path to the trained model file
        """
        self.model = None
        self.model_path = model_path
        self.model_version = None
        
        if model_path:
            self.load_model(model_path)
    
    def load_model(self, model_path: str):
        """
        Load model from file.
        
        Args:
            model_path: Path to the model file
        """
        try:
            model_path = Path(model_path)
            if not model_path.exists():
                raise FileNotFoundError(f"Model file not found: {model_path}")
            
            self.model = joblib.load(model_path)
            self.model_path = str(model_path)
            self.model_version = "v1.0.0"  # Extract from model metadata if available
            logger.info(f"Model loaded successfully from {model_path}")
        except Exception as e:
            logger.error(f"Failed to load model: {str(e)}")
            raise
    
    def predict(self, features: List[float]) -> Tuple[Any, Optional[List[float]]]:
        """
        Make a prediction.
        
        Args:
            features: List of feature values
            
        Returns:
            Tuple of (prediction, probabilities)
        """
        if self.model is None:
            raise ValueError("Model not loaded")
        
        # Convert to numpy array
        features_array = np.array(features).reshape(1, -1)
        
        # Make prediction
        prediction = self.model.predict(features_array)[0]
        
        # Get probabilities if available
        probabilities = None
        if hasattr(self.model, "predict_proba"):
            probabilities = self.model.predict_proba(features_array)[0].tolist()
        
        return prediction, probabilities
    
    def is_model_loaded(self) -> bool:
        """Check if model is loaded."""
        return self.model is not None
    
    def get_model_version(self) -> Optional[str]:
        """Get model version."""
        return self.model_version

