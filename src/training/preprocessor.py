"""Data preprocessing utilities for training."""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from typing import Optional, Dict, Any, Union
import logging
import joblib
from pathlib import Path

logger = logging.getLogger(__name__)


class DataPreprocessor:
    """Data preprocessor for training data."""
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.label_encoders: Dict[str, LabelEncoder] = {}
        self.feature_names: Optional[list] = None
        
    def fit(self, X: pd.DataFrame, categorical_columns: Optional[list] = None):
        """
        Fit the preprocessor on training data.
        
        Args:
            X: Training features
            categorical_columns: List of categorical column names
        """
        logger.info("Fitting preprocessor...")
        
        self.feature_names = X.columns.tolist()
        X_processed = X.copy()
        
        # Encode categorical variables
        if categorical_columns:
            for col in categorical_columns:
                if col in X.columns:
                    le = LabelEncoder()
                    X_processed[col] = le.fit_transform(X[col].astype(str))
                    self.label_encoders[col] = le
        
        # Fit scaler
        self.scaler.fit(X_processed.select_dtypes(include=[np.number]))
        
        logger.info("Preprocessor fitted successfully")
        
    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        """
        Transform data using fitted preprocessor.
        
        Args:
            X: Features to transform
            
        Returns:
            Transformed features
        """
        if self.feature_names is None:
            raise ValueError("Preprocessor must be fitted before transformation")
        
        X_processed = X.copy()
        
        # Encode categorical variables
        for col, le in self.label_encoders.items():
            if col in X.columns:
                X_processed[col] = le.transform(X[col].astype(str))
        
        # Scale numerical features
        numerical_cols = X_processed.select_dtypes(include=[np.number]).columns
        X_processed[numerical_cols] = self.scaler.transform(X_processed[numerical_cols])
        
        return X_processed
    
    def fit_transform(self, X: pd.DataFrame, categorical_columns: Optional[list] = None) -> pd.DataFrame:
        """Fit and transform data."""
        self.fit(X, categorical_columns)
        return self.transform(X)
    
    def save(self, file_path: Union[str, Path]):
        """Save preprocessor to file."""
        file_path = Path(file_path)
        joblib.dump({
            'scaler': self.scaler,
            'label_encoders': self.label_encoders,
            'feature_names': self.feature_names
        }, file_path)
        logger.info(f"Preprocessor saved to {file_path}")
    
    def load(self, file_path: Union[str, Path]):
        """Load preprocessor from file."""
        file_path = Path(file_path)
        data = joblib.load(file_path)
        self.scaler = data['scaler']
        self.label_encoders = data['label_encoders']
        self.feature_names = data['feature_names']
        logger.info(f"Preprocessor loaded from {file_path}")

