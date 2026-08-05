"""Statistics tracking module for Data Cleaning Engine metrics."""

from dataclasses import dataclass, field
from typing import Any, Dict


@dataclass
class CleaningStatistics:
    """Encapsulates execution metrics and summary counters for dataset cleaning."""

    records_loaded: Dict[str, int] = field(default_factory=dict)
    records_saved: Dict[str, int] = field(default_factory=dict)
    duplicates_removed: int = 0
    internal_dupes_removed: int = 0
    missing_values_fixed: int = 0
    records_dropped: int = 0
    broken_references_removed: int = 0
    normalizations_applied: int = 0
    features_created: int = 0
    elapsed_seconds: float = 0.0

    def to_dict(self) -> Dict[str, Any]:
        """Converts statistics instance to dictionary representation."""
        return {
            "elapsed_seconds": round(self.elapsed_seconds, 2),
            "total_records_loaded": sum(self.records_loaded.values()),
            "total_records_saved": sum(self.records_saved.values()),
            "duplicates_removed": self.duplicates_removed,
            "internal_dupes_removed": self.internal_dupes_removed,
            "missing_values_fixed": self.missing_values_fixed,
            "records_dropped": self.records_dropped,
            "broken_references_removed": self.broken_references_removed,
            "normalizations_applied": self.normalizations_applied,
            "features_created": self.features_created,
            "records_loaded_by_dataset": self.records_loaded,
            "records_saved_by_dataset": self.records_saved,
        }
