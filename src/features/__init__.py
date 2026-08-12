"""Data Science Feature Engineering Module."""

try:
    from src.ml.feature_engineering import FeatureEngineer
except ImportError:
    class FeatureEngineer:
        pass

__all__ = ["FeatureEngineer"]
