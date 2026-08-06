"""Movie recommendation statistics and analytics module."""

from typing import Dict, Any, List
from src.recommendation.movie_recommendation.recommendation_history import MovieRecommendationHistory


class MovieRecommendationStatistics:
    """Computes movie recommendation metrics, average scores, and latency statistics."""

    def __init__(self, history: MovieRecommendationHistory):
        self.history = history

    def get_most_recommended_movies(self, limit: int = 10) -> List[Dict[str, Any]]:
        trending = self.history.get_most_recommended_movies(limit=limit)
        return [{"movie_id": mid, "times_recommended": count} for mid, count in trending]

    def get_average_recommendation_score(self) -> float:
        all_scores = [s for event in self.history._history for s in event.scores]
        if not all_scores:
            return 0.0
        return round(sum(all_scores) / len(all_scores), 2)

    def get_average_execution_time_ms(self) -> float:
        events = self.history._history
        if not events:
            return 0.0
        return round(sum(e.execution_time_ms for e in events) / len(events), 2)

    def get_overall_stats(self) -> Dict[str, Any]:
        events = self.history._history
        total_events = len(events)
        total_recs = sum(len(e.suggested_movie_ids) for e in events)

        return {
            "total_recommendation_runs": total_events,
            "total_movies_recommended": total_recs,
            "average_score": self.get_average_recommendation_score(),
            "average_latency_ms": self.get_average_execution_time_ms(),
        }
