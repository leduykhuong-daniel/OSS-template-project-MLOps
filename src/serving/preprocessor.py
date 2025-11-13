"""Preprocessing utilities for serving."""

import numpy as np
from typing import List, Optional
import logging
import joblib
from pathlib import Path

logger = logging.getLogger(__name__)


class ServingPreprocessor:
    """Preprocessor for serving pipeline."""
    
    def __init__(self, preprocessor_path: Optional[str] = None):
        """
        Initialize preprocessor.
        
        Args:
            preprocessor_path: Path to saved preprocessor
        """
        self.preprocessor = None
        if preprocessor_path:
            self.load_preprocessor(preprocessor_path)
    
    def load_preprocessor(self, preprocessor_path: str):
        """
        Load preprocessor from file.
        
        Args:
            preprocessor_path: Path to preprocessor file
        """
        try:
            preprocessor_path = Path(preprocessor_path)
            if not preprocessor_path.exists():
                raise FileNotFoundError(f"Preprocessor file not found: {preprocessor_path}")
            
            self.preprocessor = joblib.load(preprocessor_path)
            logger.info(f"Preprocessor loaded from {preprocessor_path}")
        except Exception as e:
            logger.error(f"Failed to load preprocessor: {str(e)}")
            raise
    
    def transform(self, features: List[float]) -> np.ndarray:
        """
        Transform features using loaded preprocessor.
        
        Args:
            features: List of feature values
            
        Returns:
            Transformed features as numpy array
        """
        if self.preprocessor is None:
            logger.warning("Preprocessor not loaded, returning original features")
            return np.array(features).reshape(1, -1)
        
        features_array = np.array(features).reshape(1, -1)
        return self.preprocessor.transform(features_array)

