"""Analytics module computing metrics and performance statistics for CineVerse search engine."""

from typing import Dict, Any, List
from src.search.search_history import SearchHistory


class SearchStatistics:
    """Calculates search analytics, latency metrics, and popular entity rankings."""

    def __init__(self, history: SearchHistory):
        """Initializes SearchStatistics with reference to SearchHistory."""
        self.history = history

    def get_most_searched_queries(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Returns top searched queries across all entity categories."""
        trending = self.history.get_trending_searches(limit=limit)
        return [{"query": q, "search_count": count} for q, count in trending]

    def get_most_searched_movies(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Returns top searched movie queries."""
        trending = self.history.get_trending_searches(limit=limit, entity_type="movie")
        return [{"movie_query": q, "search_count": count} for q, count in trending]

    def get_most_searched_actors(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Returns top searched actor queries."""
        trending = self.history.get_trending_searches(limit=limit, entity_type="actor")
        return [{"actor_query": q, "search_count": count} for q, count in trending]

    def get_most_searched_genres(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Returns top searched genre queries."""
        trending = self.history.get_trending_searches(limit=limit, entity_type="genre")
        return [{"genre_query": q, "search_count": count} for q, count in trending]

    def get_most_searched_users(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Returns top searched user queries."""
        trending = self.history.get_trending_searches(limit=limit, entity_type="user")
        return [{"user_query": q, "search_count": count} for q, count in trending]

    def get_most_searched_communities(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Returns top searched community queries."""
        trending = self.history.get_trending_searches(limit=limit, entity_type="community")
        return [{"community_query": q, "search_count": count} for q, count in trending]

    def get_average_search_time_ms(self) -> float:
        """Calculates average latency in milliseconds for search query executions."""
        entries = self.history._history
        if not entries:
            return 0.0
        return round(sum(e.execution_time_ms for e in entries) / len(entries), 2)

    def get_overall_stats(self) -> Dict[str, Any]:
        """Calculates comprehensive search system analytics breakdown."""
        entries = self.history._history
        total_searches = len(entries)
        if total_searches == 0:
            return {
                "total_searches": 0,
                "average_execution_time_ms": 0.0,
                "searches_by_entity": {},
            }

        avg_time = sum(e.execution_time_ms for e in entries) / total_searches

        entity_counts: Dict[str, int] = {}
        for e in entries:
            entity_counts[e.entity_type] = entity_counts.get(e.entity_type, 0) + 1

        return {
            "total_searches": total_searches,
            "average_execution_time_ms": round(avg_time, 2),
            "searches_by_entity": entity_counts,
        }
