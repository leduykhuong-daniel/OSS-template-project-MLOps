"""FastAPI application for model serving."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging

from src.serving.api.routes import router
from src.serving.api.multi_model_routes import router as multi_model_router

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="MLOps Multi-Model Serving API",
    description="API for serving multiple machine learning models",
    version="2.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(router, prefix="/api/v1", tags=["predictions"])  # Legacy single model
app.include_router(multi_model_router, prefix="/api/v1", tags=["multi-model"])


@app.get("/")
async def root():
    """Root endpoint."""
    from src.common.model_registry import ModelRegistry
    registry = ModelRegistry()
    
    return {
        "message": "MLOps Multi-Model Serving API",
        "version": "2.0.0",
        "docs": "/docs",
        "total_models": len(registry.models),
        "production_models": len(registry.get_production_models())
    }


@app.on_event("startup")
async def startup_event():
    """Initialize on startup."""
    logger.info("Starting MLOps Model Serving API...")
    # Load model here if needed
    logger.info("API started successfully")


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown."""
    logger.info("Shutting down MLOps Model Serving API...")

