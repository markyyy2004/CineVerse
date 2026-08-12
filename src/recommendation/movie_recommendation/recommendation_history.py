"""Movie recommendation history tracking module."""

import time
from dataclasses import dataclass, field
from typing import List, Dict, Any, Tuple
from collections import Counter
from src.recommendation.movie_recommendation.recommendation_utils import logger


@dataclass
class MovieRecommendationEvent:
    """Represents a movie recommendation transaction event."""

    target_user_id: str
    suggested_movie_ids: List[str]
    scores: List[float]
    execution_time_ms: float
    timestamp: float = field(default_factory=time.time)


class MovieRecommendationHistory:
    """Logs and tracks historical movie recommendations."""

    def __init__(self, max_history_size: int = 5000):
        self.max_history_size = max_history_size
        self._history: List[MovieRecommendationEvent] = []

    def record_recommendation(
        self,
        target_user_id: str,
        recommendations: List[Any],
        execution_time_ms: float,
    ) -> None:
        suggested_ids = [str(r.movie.movie_id) if hasattr(r, "movie") else str(r[0].movie_id) for r in recommendations]
        scores = [r.score if hasattr(r, "score") else r[1] for r in recommendations]

        event = MovieRecommendationEvent(
            target_user_id=target_user_id,
            suggested_movie_ids=suggested_ids,
            scores=scores,
            execution_time_ms=execution_time_ms,
        )
        self._history.append(event)
        if len(self._history) > self.max_history_size:
            self._history.pop(0)

        logger.info(
            f"MovieRecommendationHistory: Recorded recs for user='{target_user_id}', "
            f"count={len(suggested_ids)}, time={execution_time_ms:.2f}ms"
        )

    def get_most_recommended_movies(self, limit: int = 10) -> List[Tuple[str, int]]:
        counter: Counter[str] = Counter()
        for event in self._history:
            counter.update(event.suggested_movie_ids)
        return counter.most_common(limit)

    def clear(self) -> None:
        self._history.clear()
