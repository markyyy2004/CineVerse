"""Actor analytics computation module for CineVerse platform."""

from typing import List, Dict, Any, Optional
from collections import Counter

from src.models.actor import Actor
from src.models.movie import Movie
from src.models.user import User
from src.analytics.analytics_utils import calculate_mean
from src.utilities.logger import setup_logger

logger = setup_logger(__name__)


class ActorAnalytics:
    """Computes performance, popularity, and metrics for actors."""

    def __init__(
        self,
        actors: List[Actor],
        movies: Optional[List[Movie]] = None,
        users: Optional[List[User]] = None,
    ):
        """Initializes ActorAnalytics instance.
        
        Args:
            actors: List of Actor domain objects.
            movies: List of Movie domain objects.
            users: List of User domain objects.
        """
        self.actors = actors
        self.actor_map = {a.actor_id: a for a in actors}
        self.movies = movies or []
        self.users = users or []

        # Precompute movie stats per actor
        self.actor_movies: Dict[str, List[Movie]] = {}
        for m in self.movies:
            for a_id in m.actor_ids:
                a_str = str(a_id)
                if a_str not in self.actor_movies:
                    self.actor_movies[a_str] = []
                self.actor_movies[a_str].append(m)

    def get_most_popular_actor(self) -> Optional[Actor]:
        """Identifies most popular actor based on user favorites and filmography watches."""
        fav_counter: Counter[str] = Counter()
        for u in self.users:
            for a_id in u.favorite_actors:
                fav_counter[str(a_id)] += 1

        if fav_counter:
            top_id, _ = fav_counter.most_common(1)[0]
            if top_id in self.actor_map:
                return self.actor_map[top_id]

        if not self.actors:
            return None
        # Fallback to actor with most known movies
        return max(self.actors, key=lambda a: len(a.known_for_movie_ids))

    def get_highest_rated_actor(self) -> Optional[Actor]:
        """Returns actor with highest mean rating across their movies."""
        best_actor: Optional[Actor] = None
        best_rating = -1.0

        for actor in self.actors:
            movies = self.actor_movies.get(str(actor.actor_id), [])
            ratings = [m.average_rating for m in movies if m.average_rating > 0]
            if ratings:
                avg = calculate_mean(ratings)
                if avg > best_rating:
                    best_rating = avg
                    best_actor = actor

        return best_actor or (self.actors[0] if self.actors else None)

    def get_most_watched_actor(self) -> Optional[Actor]:
        """Identifies actor whose movies have been watched the most."""
        actor_watches: Counter[str] = Counter()
        for u in self.users:
            for m_id in u.watched_movies:
                m_str = str(m_id)
                for actor_id, movies in self.actor_movies.items():
                    if any(m.movie_id == m_str for m in movies):
                        actor_watches[actor_id] += 1

        if actor_watches:
            top_id, _ = actor_watches.most_common(1)[0]
            if top_id in self.actor_map:
                return self.actor_map[top_id]

        return self.get_most_popular_actor()

    def get_actor_movie_counts(self, limit: int = 10) -> Dict[str, int]:
        """Returns map of actor name to movie count."""
        counts = {}
        for a in self.actors:
            m_count = len(self.actor_movies.get(str(a.actor_id), a.known_for_movie_ids))
            counts[a.name] = m_count
        sorted_counts = dict(sorted(counts.items(), key=lambda x: x[1], reverse=True)[:limit])
        return sorted_counts

    def get_actor_popularity_trends(self, limit: int = 5) -> List[Dict[str, Any]]:
        """Returns top actors and their popularity index score."""
        results = []
        for a in self.actors:
            movies = self.actor_movies.get(str(a.actor_id), [])
            total_votes = sum(m.vote_count for m in movies)
            avg_rating = calculate_mean([m.average_rating for m in movies]) if movies else 0.0
            score = round(total_votes * avg_rating, 2)
            results.append({
                "actor_id": a.actor_id,
                "name": a.name,
                "movie_count": len(movies),
                "popularity_score": score,
            })
        results.sort(key=lambda x: float(str(x["popularity_score"])), reverse=True)
        return results[:limit]

    def get_most_recommended_actor(self) -> Optional[Actor]:
        """Returns top recommended actor."""
        return self.get_highest_rated_actor()

    def get_all_actor_kpis(self) -> Dict[str, Any]:
        """Calculates and aggregates all actor metrics."""
        most_pop = self.get_most_popular_actor()
        highest_rated = self.get_highest_rated_actor()
        most_watched = self.get_most_watched_actor()

        return {
            "total_actors": len(self.actors),
            "most_popular_actor": most_pop.name if most_pop else "N/A",
            "highest_rated_actor": highest_rated.name if highest_rated else "N/A",
            "most_watched_actor": most_watched.name if most_watched else "N/A",
            "top_actors_by_movie_count": self.get_actor_movie_counts(5),
            "popularity_trends": self.get_actor_popularity_trends(5),
        }
