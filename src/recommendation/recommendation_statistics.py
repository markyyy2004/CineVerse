"""Statistics and performance analytics module for recommendation engine."""

from typing import Dict, Any, List, Tuple
from src.recommendation.recommendation_history import RecommendationHistory


class RecommendationStatistics:
    """Computes recommendation metrics, average scores, and latency statistics."""

    def __init__(self, history: RecommendationHistory):
        """Initializes with reference to RecommendationHistory."""
        self.history = history

    def get_most_recommended_users(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Returns top suggested candidate user IDs and recommendation count."""
        trending = self.history.get_most_recommended_users(limit=limit)
        return [{"candidate_user_id": uid, "times_recommended": count} for uid, count in trending]

    def get_average_recommendation_score(self) -> float:
        """Calculates mean recommendation score across all served recommendations."""
        all_scores = [s for event in self.history._history for s in event.scores]
        if not all_scores:
            return 0.0
        return round(sum(all_scores) / len(all_scores), 2)

    def get_average_execution_time_ms(self) -> float:
        """Calculates average latency in milliseconds for generating recommendations."""
        events = self.history._history
        if not events:
            return 0.0
        return round(sum(e.execution_time_ms for e in events) / len(events), 2)

    def get_overall_stats(self) -> Dict[str, Any]:
        """Returns comprehensive metrics summary."""
        events = self.history._history
        total_events = len(events)
        total_recs = sum(len(e.suggested_user_ids) for e in events)

        return {
            "total_recommendation_runs": total_events,
            "total_recommendations_served": total_recs,
            "average_score": self.get_average_recommendation_score(),
            "average_latency_ms": self.get_average_execution_time_ms(),
        }
