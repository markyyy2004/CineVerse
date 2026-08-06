"""Search history tracking module recording user search queries, timestamps, and metrics."""

import time
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional, Tuple
from collections import Counter
from src.search.search_utils import logger


@dataclass
class SearchEntry:
    """Represents an individual search query transaction."""

    query: str
    entity_type: str
    result_count: int
    execution_time_ms: float
    user_id: Optional[str] = None
    timestamp: float = field(default_factory=time.time)

    def to_dict(self) -> Dict[str, Any]:
        """Converts search record entry to dictionary."""
        return {
            "query": self.query,
            "entity_type": self.entity_type,
            "result_count": self.result_count,
            "execution_time_ms": self.execution_time_ms,
            "user_id": self.user_id,
            "timestamp": self.timestamp,
        }


class SearchHistory:
    """Stores and analyzes historical search queries executed in CineVerse."""

    def __init__(self, max_history_size: int = 5000):
        """Initializes search history logger."""
        self.max_history_size = max_history_size
        self._history: List[SearchEntry] = []

    def record_search(
        self,
        entity_type: str,
        query: str,
        result_count: int,
        execution_time_ms: float,
        user_id: Optional[str] = None,
    ) -> None:
        """Records a new search event."""
        if not query.strip():
            return

        entry = SearchEntry(
            query=query.strip(),
            entity_type=entity_type,
            result_count=result_count,
            execution_time_ms=execution_time_ms,
            user_id=user_id,
        )
        self._history.append(entry)
        if len(self._history) > self.max_history_size:
            self._history.pop(0)

        logger.info(
            f"SearchHistory: Recorded query='{query}', entity={entity_type}, "
            f"results={result_count}, time={execution_time_ms:.2f}ms"
        )

    def get_user_history(self, user_id: str, limit: int = 20) -> List[Dict[str, Any]]:
        """Retrieves recent searches conducted by a specific user."""
        user_entries = [e.to_dict() for e in reversed(self._history) if e.user_id == user_id]
        return user_entries[:limit]

    def get_recent_searches(self, limit: int = 20) -> List[Dict[str, Any]]:
        """Retrieves recent global searches."""
        return [e.to_dict() for e in reversed(self._history[-limit:])]

    def get_trending_searches(self, limit: int = 10, entity_type: Optional[str] = None) -> List[Tuple[str, int]]:
        """Calculates trending search queries based on frequency."""
        entries = self._history
        if entity_type:
            entries = [e for e in entries if e.entity_type == entity_type]

        counter = Counter(e.query.lower() for e in entries if e.query)
        return counter.most_common(limit)

    def clear(self) -> None:
        """Clears all stored search history."""
        self._history.clear()
