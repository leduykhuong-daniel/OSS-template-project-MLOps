"""API routes for multi-model serving."""

from fastapi import APIRouter, HTTPException, Path as PathParam
from typing import List, Dict, Any
import logging

from src.serving.api.models import PredictionRequest, PredictionResponse
from src.serving.multi_model_router import MultiModelRouter
from src.common.model_registry import ModelRegistry

logger = logging.getLogger(__name__)

router = APIRouter()
model_router = MultiModelRouter()
registry = ModelRegistry()


@router.get("/models", response_model=Dict[str, Any])
async def list_models(
    stage: str = None,
    status: str = None,
    model_type: str = None
):
    """
    List all available models with optional filters.
    
    Args:
        stage: Filter by stage
        status: Filter by status
        model_type: Filter by model type
    """
    models = registry.list_models(stage=stage, status=status, model_type=model_type)
    
    return {
        "models": [model.to_dict() for model in models],
        "total": len(models)
    }


@router.get("/models/{model_id}", response_model=Dict[str, Any])
async def get_model_info(model_id: str = PathParam(..., description="Model identifier")):
    """Get information about a specific model."""
    model_info = model_router.get_model_info(model_id)
    
    if not model_info:
        raise HTTPException(status_code=404, detail=f"Model not found: {model_id}")
    
    return model_info


@router.post("/models/{model_id}/predict", response_model=PredictionResponse)
async def predict(
    model_id: str = PathParam(..., description="Model identifier"),
    request: PredictionRequest = ...
):
    """
    Make a prediction using a specific model.
    
    Args:
        model_id: Model identifier
        request: Prediction request with features
    """
    try:
        if not model_router.is_model_loaded(model_id):
            model_router.load_model(model_id)
        
        prediction, probabilities = model_router.predict(model_id, request.features)
        
        model_info = model_router.get_model_info(model_id)
        model_version = model_info.get('version') if model_info else None
        
        return PredictionResponse(
            prediction=prediction,
            probabilities=probabilities,
            model_version=model_version
        )
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Prediction error for model {model_id}: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")


@router.post("/models/{model_id}/predict/batch", response_model=List[PredictionResponse])
async def predict_batch(
    model_id: str = PathParam(..., description="Model identifier"),
    requests: List[PredictionRequest] = ...
):
    """
    Make batch predictions using a specific model.
    
    Args:
        model_id: Model identifier
        requests: List of prediction requests
    """
    try:
        if not model_router.is_model_loaded(model_id):
            model_router.load_model(model_id)
        
        features_list = [req.features for req in requests]
        results = model_router.predict_batch(model_id, features_list)
        
        model_info = model_router.get_model_info(model_id)
        model_version = model_info.get('version') if model_info else None
        
        responses = []
        for prediction, probabilities in results:
            responses.append(PredictionResponse(
                prediction=prediction,
                probabilities=probabilities,
                model_version=model_version
            ))
        
        return responses
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Batch prediction error for model {model_id}: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Batch prediction failed: {str(e)}")


@router.post("/workflows/{workflow_name}/predict", response_model=Dict[str, Any])
async def workflow_predict(
    workflow_name: str = PathParam(..., description="Workflow name"),
    request: Dict[str, Any] = ...
):
    """
    Execute end-to-end workflow prediction.
    
    Args:
        workflow_name: Workflow name
        request: Request with initial features
    """
    try:
        workflow_models = registry.get_workflow_models(workflow_name)
        
        if not workflow_models:
            raise HTTPException(status_code=404, detail=f"Workflow not found: {workflow_name}")
        
        results = {}
        features = request.get('features', [])
        
        # Execute models in workflow order
        for model in workflow_models:
            try:
                prediction, probabilities = model_router.predict(model.model_id, features)
                results[model.model_id] = {
                    "prediction": prediction,
                    "probabilities": probabilities,
                    "model_name": model.name
                }
            except Exception as e:
                logger.error(f"Error in workflow model {model.model_id}: {str(e)}")
                results[model.model_id] = {"error": str(e)}
        
        return {
            "workflow": workflow_name,
            "results": results
        }
    except Exception as e:
        logger.error(f"Workflow prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Workflow prediction failed: {str(e)}")


@router.post("/models/{model_id}/reload")
async def reload_model(model_id: str = PathParam(..., description="Model identifier")):
    """Reload a model (useful for model updates)."""
    try:
        model_router.reload_model(model_id)
        return {"message": f"Model {model_id} reloaded successfully"}
    except Exception as e:
        logger.error(f"Model reload error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Model reload failed: {str(e)}")

