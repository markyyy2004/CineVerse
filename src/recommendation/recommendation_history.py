"""Recommendation history tracking module recording served suggestions and metrics."""

import time
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional, Tuple
from collections import Counter
from src.recommendation.people_you_may_know import FriendRecommendation
from src.recommendation.recommendation_utils import logger


@dataclass
class RecommendationEvent:
    """Represents a recommendation transaction event."""

    target_user_id: str
    suggested_user_ids: List[str]
    scores: List[float]
    execution_time_ms: float
    timestamp: float = field(default_factory=time.time)


class RecommendationHistory:
    """Logs and provides historical access to served recommendations."""

    def __init__(self, max_history_size: int = 5000):
        """Initializes history storage."""
        self.max_history_size = max_history_size
        self._history: List[RecommendationEvent] = []

    def record_recommendation(
        self,
        target_user_id: str,
        recommendations: List[FriendRecommendation],
        execution_time_ms: float,
    ) -> None:
        """Records a recommendation transaction."""
        suggested_ids = [str(r.candidate.id) for r in recommendations]
        scores = [r.score for r in recommendations]

        event = RecommendationEvent(
            target_user_id=target_user_id,
            suggested_user_ids=suggested_ids,
            scores=scores,
            execution_time_ms=execution_time_ms,
        )
        self._history.append(event)
        if len(self._history) > self.max_history_size:
            self._history.pop(0)

        logger.info(
            f"RecommendationHistory: Recorded PYMK for user='{target_user_id}', "
            f"count={len(suggested_ids)}, time={execution_time_ms:.2f}ms"
        )

    def get_most_recommended_users(self, limit: int = 10) -> List[Tuple[str, int]]:
        """Finds user IDs most frequently suggested across all recommendations."""
        counter: Counter[str] = Counter()
        for event in self._history:
            counter.update(event.suggested_user_ids)
        return counter.most_common(limit)

    def clear(self) -> None:
        """Clears recommendation history records."""
        self._history.clear()
