"""Historical metric snapshot tracking and trend history storage."""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List, Optional
from src.utilities.logger import setup_logger

logger = setup_logger(__name__)


class AnalyticsHistory:
    """Manages historical snapshots of platform analytics metrics over time."""

    def __init__(self, history_file: Optional[Path] = None):
        """Initializes the AnalyticsHistory store.
        
        Args:
            history_file: File path to save/load historical metric snapshots.
        """
        self.history_file = history_file or Path("data/analytics_history.json")
        self.snapshots: List[Dict[str, Any]] = []
        self.load_history()

    def record_snapshot(self, metrics: Dict[str, Any]) -> Dict[str, Any]:
        """Captures a point-in-time snapshot of metrics.
        
        Args:
            metrics: Dictionary of metric values.
            
        Returns:
            The recorded snapshot entry with timestamp.
        """
        timestamp = datetime.now().isoformat()
        snapshot = {
            "timestamp": timestamp,
            "metrics": metrics,
        }
        self.snapshots.append(snapshot)
        self.save_history()
        logger.info(f"Analytics metric snapshot recorded at {timestamp}")
        return snapshot

    def get_latest_snapshot(self) -> Optional[Dict[str, Any]]:
        """Returns the most recently recorded metrics snapshot."""
        if not self.snapshots:
            return None
        return self.snapshots[-1]

    def get_history(self, limit: Optional[int] = None) -> List[Dict[str, Any]]:
        """Returns recorded historical snapshots up to specified limit."""
        if limit is None:
            return self.snapshots
        return self.snapshots[-limit:]

    def save_history(self) -> None:
        """Persists historical snapshots to JSON file."""
        try:
            self.history_file.parent.mkdir(parents=True, exist_ok=True)
            with open(self.history_file, "w", encoding="utf-8") as f:
                json.dump(self.snapshots, f, indent=2)
        except Exception as e:
            logger.error(f"Failed to save analytics history: {e}")

    def load_history(self) -> None:
        """Loads historical snapshots from JSON file if available."""
        if self.history_file.exists():
            try:
                with open(self.history_file, "r", encoding="utf-8") as f:
                    self.snapshots = json.load(f)
                logger.info(f"Loaded {len(self.snapshots)} analytics snapshots from history.")
            except Exception as e:
                logger.error(f"Failed to load analytics history: {e}")
                self.snapshots = []
