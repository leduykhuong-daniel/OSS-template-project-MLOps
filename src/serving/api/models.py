"""Pydantic models for API request/response validation."""

from pydantic import BaseModel, Field
from typing import List, Optional, Any


class PredictionRequest(BaseModel):
    """Request model for predictions."""
    
    features: List[float] = Field(..., description="Feature values for prediction")
    feature_names: Optional[List[str]] = Field(None, description="Feature names (optional)")
    
    class Config:
        json_schema_extra = {
            "example": {
                "features": [1.0, 2.0, 3.0, 4.0],
                "feature_names": ["feature1", "feature2", "feature3", "feature4"]
            }
        }


class PredictionResponse(BaseModel):
    """Response model for predictions."""
    
    prediction: Any = Field(..., description="Model prediction")
    probabilities: Optional[List[float]] = Field(None, description="Prediction probabilities (if available)")
    model_version: Optional[str] = Field(None, description="Model version used for prediction")
    
    class Config:
        json_schema_extra = {
            "example": {
                "prediction": 1,
                "probabilities": [0.2, 0.8],
                "model_version": "v1.0.0"
            }
        }


class HealthResponse(BaseModel):
    """Health check response."""
    
    status: str = Field(..., description="Service status")
    model_loaded: bool = Field(..., description="Whether model is loaded")
    version: Optional[str] = Field(None, description="Service version")

