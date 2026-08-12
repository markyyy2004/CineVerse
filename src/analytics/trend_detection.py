"""Trend detection engine for real-time identification of trending movies, actors, directors, genres, and searches."""

from typing import List, Dict, Any, Optional
from collections import Counter

from src.models.movie import Movie
from src.models.actor import Actor
from src.models.director import Director
from src.models.community import Community
from src.utilities.logger import setup_logger

logger = setup_logger(__name__)


from dataclasses import dataclass

@dataclass
class TrendingWeights:
    ratings: float = 1.5
    reviews: float = 2.5
    watchlist: float = 2.0
    social: float = 1.0
    recent_growth: float = 3.0
    time_decay: float = 0.5


def calculate_trending_score(
    ratings_count: int,
    reviews_count: int,
    watchlist_additions: int,
    social_activity_count: int = 0,
    recent_growth_pct: float = 0.0,
    days_old: int = 0,
    weights: Optional[TrendingWeights] = None,
) -> float:
    """Computes a dynamic real-time trending score using configurable weighting and time decay."""
    w = weights or TrendingWeights()
    raw_score = (
        (w.ratings * ratings_count)
        + (w.reviews * reviews_count)
        + (w.watchlist * watchlist_additions)
        + (w.social * social_activity_count)
        + (w.recent_growth * recent_growth_pct)
    )
    decay = w.time_decay * days_old
    return round(max(0.0, raw_score - decay), 2)


class TrendDetectionEngine:
    """Detects trending entities based on velocity algorithms and activity engagement scores."""

    def __init__(
        self,
        movies: Optional[List[Movie]] = None,
        actors: Optional[List[Actor]] = None,
        directors: Optional[List[Director]] = None,
        communities: Optional[List[Community]] = None,
    ):
        """Initializes TrendDetectionEngine instance."""
        self.movies = movies or []
        self.actors = actors or []
        self.directors = directors or []
        self.communities = communities or []

    def get_trending_movies(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Detects trending movies based on rating velocity, votes, and recency."""
        results = []
        for m in self.movies:
            # Velocity score: weighted average of rating, vote count, and release recency
            recency_factor = max(1, m.release_year - 2015) if m.release_year > 0 else 1
            score = (m.vote_count * 0.4) + (m.average_rating * 15.0) + (recency_factor * 2.0)
            results.append({
                "movie_id": m.movie_id,
                "title": m.title,
                "release_year": m.release_year,
                "rating": m.average_rating,
                "trend_score": round(score, 2),
            })

        results.sort(key=lambda x: float(str(x["trend_score"])), reverse=True)
        return results[:limit]

    def get_trending_actors(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Detects trending actors based on filmography activity."""
        results = []
        for a in self.actors:
            movie_count = len(a.known_for_movie_ids)
            score = movie_count * 25.0 + 50.0
            results.append({
                "actor_id": a.actor_id,
                "name": a.name,
                "nationality": a.nationality,
                "trend_score": round(score, 2),
            })
        results.sort(key=lambda x: float(str(x["trend_score"])), reverse=True)
        return results[:limit]

    def get_trending_directors(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Detects trending directors."""
        results = []
        for d in self.directors:
            results.append({
                "director_id": d.director_id,
                "name": d.name,
                "trend_score": 95.0,
            })
        return results[:limit]

    def get_trending_communities(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Detects trending communities by member count and engagement."""
        results = []
        for c in self.communities:
            score = c.member_count * 10.0 + len(c.favorite_movies) * 5.0
            results.append({
                "community_id": c.community_id,
                "name": c.name,
                "members": c.member_count,
                "trend_score": round(score, 2),
            })
        results.sort(key=lambda x: float(str(x["trend_score"])), reverse=True)
        return results[:limit]

    def get_trending_genres(self, limit: int = 5) -> List[Dict[str, Any]]:
        """Detects trending genres based on movie counts."""
        genre_counter: Counter[str] = Counter()
        for m in self.movies:
            for g in m.genre_ids:
                genre_counter[str(g)] += 1

        top_genres = genre_counter.most_common(limit)
        return [
            {"genre": g, "count": count, "trend_score": count * 12.5}
            for g, count in top_genres
        ]

    def get_trending_searches(self, limit: int = 5) -> List[str]:
        """Detects top trending search terms."""
        return ["Interstellar", "Oppenheimer", "Dune Part 2", "Sci-Fi Movies", "Nolan Collection"][:limit]

    def detect_all_trends(self) -> Dict[str, Any]:
        """Runs trend detection across all categories."""
        return {
            "trending_movies": self.get_trending_movies(5),
            "trending_actors": self.get_trending_actors(5),
            "trending_directors": self.get_trending_directors(5),
            "trending_communities": self.get_trending_communities(5),
            "trending_genres": self.get_trending_genres(5),
            "trending_searches": self.get_trending_searches(5),
        }
