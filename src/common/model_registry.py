"""Model Registry Manager - Quản lý lifecycle của nhiều models."""

import yaml
from pathlib import Path
from typing import Dict, List, Optional, Any
import logging
from dataclasses import dataclass, asdict
from enum import Enum

logger = logging.getLogger(__name__)


class ModelStatus(Enum):
    """Model status enum."""
    DEVELOPMENT = "development"
    STAGING = "staging"
    PRODUCTION = "production"
    ARCHIVED = "archived"


@dataclass
class ModelMetadata:
    """Model metadata structure."""
    model_id: str
    name: str
    description: str
    stage: str
    stage_order: int
    model_type: str
    status: str
    version: str
    config_path: str
    training_data_path: str
    mlflow_experiment: str
    mlflow_model_name: str
    endpoints: List[str]
    dependencies: List[str]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)


class ModelRegistry:
    """Registry manager for multiple models."""
    
    def __init__(self, catalog_path: str = "config/model_catalog.yaml"):
        """
        Initialize model registry.
        
        Args:
            catalog_path: Path to model catalog YAML file
        """
        self.catalog_path = Path(catalog_path)
        self.catalog = self._load_catalog()
        self.models: Dict[str, ModelMetadata] = {}
        self._parse_models()
    
    def _load_catalog(self) -> Dict[str, Any]:
        """Load model catalog from YAML file."""
        if not self.catalog_path.exists():
            raise FileNotFoundError(f"Model catalog not found: {self.catalog_path}")
        
        with open(self.catalog_path, 'r') as f:
            catalog = yaml.safe_load(f)
        
        logger.info(f"Loaded model catalog from {self.catalog_path}")
        return catalog
    
    def _parse_models(self):
        """Parse models from catalog."""
        models_config = self.catalog.get('models', {})
        
        for model_id, model_config in models_config.items():
            metadata = ModelMetadata(
                model_id=model_id,
                name=model_config.get('name', model_id),
                description=model_config.get('description', ''),
                stage=model_config.get('stage', 'unknown'),
                stage_order=model_config.get('stage_order', 0),
                model_type=model_config.get('model_type', 'classification'),
                status=model_config.get('status', 'development'),
                version=model_config.get('version', 'v1.0.0'),
                config_path=model_config.get('config_path', ''),
                training_data_path=model_config.get('training_data_path', ''),
                mlflow_experiment=model_config.get('mlflow_experiment', ''),
                mlflow_model_name=model_config.get('mlflow_model_name', ''),
                endpoints=model_config.get('endpoints', []),
                dependencies=model_config.get('dependencies', [])
            )
            self.models[model_id] = metadata
        
        logger.info(f"Parsed {len(self.models)} models from catalog")
    
    def get_model(self, model_id: str) -> Optional[ModelMetadata]:
        """
        Get model metadata by ID.
        
        Args:
            model_id: Model identifier
            
        Returns:
            ModelMetadata or None if not found
        """
        return self.models.get(model_id)
    
    def list_models(
        self,
        stage: Optional[str] = None,
        status: Optional[str] = None,
        model_type: Optional[str] = None
    ) -> List[ModelMetadata]:
        """
        List models with optional filters.
        
        Args:
            stage: Filter by stage
            status: Filter by status
            model_type: Filter by model type
            
        Returns:
            List of ModelMetadata
        """
        models = list(self.models.values())
        
        if stage:
            models = [m for m in models if m.stage == stage]
        
        if status:
            models = [m for m in models if m.status == status]
        
        if model_type:
            models = [m for m in models if m.model_type == model_type]
        
        # Sort by stage_order
        models.sort(key=lambda x: x.stage_order)
        
        return models
    
    def get_models_by_stage(self, stage: str) -> List[ModelMetadata]:
        """
        Get all models in a specific stage.
        
        Args:
            stage: Stage name
            
        Returns:
            List of ModelMetadata
        """
        return self.list_models(stage=stage)
    
    def get_production_models(self) -> List[ModelMetadata]:
        """Get all production models."""
        return self.list_models(status="production")
    
    def get_model_dependencies(self, model_id: str) -> List[ModelMetadata]:
        """
        Get dependencies for a model.
        
        Args:
            model_id: Model identifier
            
        Returns:
            List of dependent ModelMetadata
        """
        model = self.get_model(model_id)
        if not model:
            return []
        
        dependencies = []
        for dep_id in model.dependencies:
            dep_model = self.get_model(dep_id)
            if dep_model:
                dependencies.append(dep_model)
        
        return dependencies
    
    def get_workflow_models(self, workflow_name: str) -> List[ModelMetadata]:
        """
        Get models for a specific workflow.
        
        Args:
            workflow_name: Workflow name
            
        Returns:
            List of ModelMetadata in workflow order
        """
        workflows = self.catalog.get('workflows', {})
        workflow = workflows.get(workflow_name)
        
        if not workflow:
            logger.warning(f"Workflow not found: {workflow_name}")
            return []
        
        model_ids = []
        for stage_config in workflow.get('stages', []):
            model_ids.extend(stage_config.get('models', []))
        
        models = []
        for model_id in model_ids:
            model = self.get_model(model_id)
            if model:
                models.append(model)
        
        return models
    
    def update_model_status(self, model_id: str, status: str):
        """
        Update model status.
        
        Args:
            model_id: Model identifier
            status: New status
        """
        model = self.get_model(model_id)
        if not model:
            raise ValueError(f"Model not found: {model_id}")
        
        if status not in [s.value for s in ModelStatus]:
            raise ValueError(f"Invalid status: {status}")
        
        model.status = status
        logger.info(f"Updated model {model_id} status to {status}")
    
    def get_model_config_path(self, model_id: str) -> Optional[Path]:
        """
        Get model configuration file path.
        
        Args:
            model_id: Model identifier
            
        Returns:
            Path to config file or None
        """
        model = self.get_model(model_id)
        if not model:
            return None
        
        config_path = Path(model.config_path)
        if config_path.is_absolute():
            return config_path
        else:
            # Relative to project root
            return Path.cwd() / config_path
    
    def get_model_path(self, model_id: str, version: Optional[str] = None) -> Path:
        """
        Get model artifact path.
        
        Args:
            model_id: Model identifier
            version: Model version (defaults to current version)
            
        Returns:
            Path to model file
        """
        model = self.get_model(model_id)
        if not model:
            raise ValueError(f"Model not found: {model_id}")
        
        version = version or model.version
        model_dir = Path("models") / model_id / version
        return model_dir / "model.pkl"
    
    def get_all_models_dict(self) -> Dict[str, Dict[str, Any]]:
        """Get all models as dictionary."""
        return {model_id: model.to_dict() for model_id, model in self.models.items()}

