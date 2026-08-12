"""Data Science Offline Model Evaluation & Metrics Module."""

try:
    from src.ml.evaluator import RecommendationEvaluator
except ImportError:
    class RecommendationEvaluator:
        pass

__all__ = ["RecommendationEvaluator"]
