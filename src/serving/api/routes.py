"""API routes for model serving."""

from fastapi import APIRouter, HTTPException
from typing import List
import logging

from src.serving.api.models import PredictionRequest, PredictionResponse, HealthResponse
from src.serving.predictor import ModelPredictor

logger = logging.getLogger(__name__)

router = APIRouter()
predictor = ModelPredictor()


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    return HealthResponse(
        status="healthy",
        model_loaded=predictor.is_model_loaded(),
        version="1.0.0"
    )


@router.post("/predict", response_model=PredictionResponse)
async def predict(request: PredictionRequest):
    """
    Make a prediction using the trained model.
    
    Args:
        request: Prediction request with features
        
    Returns:
        Prediction response with prediction and probabilities
    """
    try:
        if not predictor.is_model_loaded():
            raise HTTPException(status_code=503, detail="Model not loaded")
        
        prediction, probabilities = predictor.predict(request.features)
        
        return PredictionResponse(
            prediction=prediction,
            probabilities=probabilities,
            model_version=predictor.get_model_version()
        )
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")


@router.post("/predict/batch", response_model=List[PredictionResponse])
async def predict_batch(requests: List[PredictionRequest]):
    """
    Make batch predictions.
    
    Args:
        requests: List of prediction requests
        
    Returns:
        List of prediction responses
    """
    try:
        if not predictor.is_model_loaded():
            raise HTTPException(status_code=503, detail="Model not loaded")
        
        results = []
        for request in requests:
            prediction, probabilities = predictor.predict(request.features)
            results.append(PredictionResponse(
                prediction=prediction,
                probabilities=probabilities,
                model_version=predictor.get_model_version()
            ))
        
        return results
    except Exception as e:
        logger.error(f"Batch prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Batch prediction failed: {str(e)}")

