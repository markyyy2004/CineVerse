"""CineVerse Data Cleaning & Preprocessing Engine.

Provides modular cleaning components: DataCleaner, DuplicateCleaner,
MissingValueHandler, RelationshipValidator, Normalizer, FeatureEngineer,
CleaningStatistics, ReportGenerator, and CleaningPipeline.
"""

from src.data_cleaning.cleaner import DataCleaner
from src.data_cleaning.cleaning_pipeline import CleaningPipeline
from src.data_cleaning.duplicate_cleaner import DuplicateCleaner
from src.data_cleaning.feature_engineering import FeatureEngineer
from src.data_cleaning.missing_value_handler import MissingValueHandler
from src.data_cleaning.normalizer import Normalizer
from src.data_cleaning.relationship_validator import RelationshipValidator
from src.data_cleaning.report_generator import ReportGenerator
from src.data_cleaning.statistics import CleaningStatistics

__all__ = [
    "DataCleaner",
    "CleaningPipeline",
    "DuplicateCleaner",
    "MissingValueHandler",
    "RelationshipValidator",
    "Normalizer",
    "FeatureEngineer",
    "CleaningStatistics",
    "ReportGenerator",
]
