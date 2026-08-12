"""FastAPI MLOps Router serving online inference, model registry, metrics, and retraining endpoints."""

from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field
from fastapi import APIRouter, Query, BackgroundTasks

from src.mlops.inference_service import default_inference_service
from src.mlops.model_registry import default_mlops_registry
from src.mlops.metrics_collector import default_metrics_collector
from src.mlops.model_monitor import default_model_monitor
from src.mlops.drift_detection import default_drift_detector
from src.mlops.retraining import default_retraining_pipeline
from src.api.schemas.common_schema import success_response

router = APIRouter(prefix="/ml", tags=["MLOps & AI Platform"])


class PredictRequest(BaseModel):
    user_id: str = Field(..., json_schema_extra={"example": "u1"})
    top_n: int = Field(10, ge=1, le=50)
    model_type: str = Field("hybrid", json_schema_extra={"example": "hybrid"})
    exclude_ids: Optional[List[str]] = None


@router.post("/predict", summary="Real-time Online ML Recommendation Prediction")
def predict_online(request: PredictRequest):
    """Serves real-time online ML recommendations (<100ms response time)."""
    result = default_inference_service.get_online_recommendations(
        user_id=request.user_id,
        top_n=request.top_n,
        exclude_ids=request.exclude_ids,
        model_type=request.model_type,
    )
    default_metrics_collector.record_prediction(latency_ms=result.get("latency_ms", 10.0))
    return success_response(data=result, message="Online ML recommendations generated successfully")


@router.post("/train", summary="Trigger Automated MLOps Model Retraining")
def trigger_training(background_tasks: BackgroundTasks, force: bool = Query(False)):
    """Triggers background automated model retraining, validation, and deployment pipeline."""
    background_tasks.add_task(default_retraining_pipeline.run_automated_retraining, force)
    return success_response(
        data={"status": "Retraining task initiated in background", "force_mode": force},
        message="MLOps retraining pipeline started",
    )


@router.get("/models", summary="List Registered Models & Active Production Versions")
def list_models():
    """Returns registered models, version tags, metrics, and lifecycle stages."""
    models = default_mlops_registry.list_registered_models()
    return success_response(data=models, message="Registered models retrieved successfully")


@router.get("/metrics", summary="View MLOps Operational Metrics & SLAs")
def get_metrics():
    """Retrieves prediction throughput, latency distribution (p95), error rates, and cache hit metrics."""
    report = default_model_monitor.get_monitoring_report()
    return success_response(data=report, message="MLOps monitoring metrics retrieved")


@router.get("/drift", summary="Data & Concept Drift Analysis Report")
def get_drift_report():
    """Calculates distribution shift statistics and retraining recommendations."""
    drift_report = default_drift_detector.detect_drift()
    return success_response(data=drift_report, message="Drift analysis report generated")
