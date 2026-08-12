"""Movie analytics computation module for CineVerse platform."""

from typing import List, Dict, Any, Optional
from collections import Counter

from src.models.movie import Movie
from src.models.user import User
from src.models.review import Review
from src.models.rating import Rating
from src.analytics.analytics_utils import calculate_mean, safe_divide
from src.utilities.logger import setup_logger

logger = setup_logger(__name__)


class MovieAnalytics:
    """Computes analytics for movies, genres, distributions, and rankings."""

    def __init__(
        self,
        movies: List[Movie],
        users: Optional[List[User]] = None,
        reviews: Optional[List[Review]] = None,
        ratings: Optional[List[Rating]] = None,
    ):
        """Initializes MovieAnalytics instance.
        
        Args:
            movies: List of Movie domain objects.
            users: Optional list of User objects for watching/reviewing activity cross-referencing.
            reviews: Optional list of Review objects.
            ratings: Optional list of Rating objects.
        """
        self.movies = movies
        self.movie_map = {m.movie_id: m for m in movies}
        self.users = users or []
        self.reviews = reviews or []
        self.ratings = ratings or []

    def get_total_movies(self) -> int:
        """Returns total movie count."""
        return len(self.movies)

    def get_average_rating(self) -> float:
        """Calculates average rating across all movies."""
        ratings = [m.average_rating for m in self.movies if m.average_rating > 0]
        if not ratings:
            return 0.0
        return round(calculate_mean(ratings), 2)

    def get_highest_rated_movie(self) -> Optional[Movie]:
        """Returns highest rated movie."""
        if not self.movies:
            return None
        return max(self.movies, key=lambda m: (m.average_rating, m.vote_count))

    def get_lowest_rated_movie(self) -> Optional[Movie]:
        """Returns lowest rated movie (with at least 1 vote if possible)."""
        voted_movies = [m for m in self.movies if m.vote_count > 0]
        target = voted_movies if voted_movies else self.movies
        if not target:
            return None
        return min(target, key=lambda m: (m.average_rating, -m.vote_count))

    def get_most_watched_movie(self) -> Optional[Movie]:
        """Identifies most watched movie across user watch histories or vote count."""
        watch_counter: Counter[str] = Counter()
        for u in self.users:
            for m_id in u.watched_movies:
                watch_counter[str(m_id)] += 1

        if watch_counter:
            top_id, _ = watch_counter.most_common(1)[0]
            if top_id in self.movie_map:
                return self.movie_map[top_id]

        if not self.movies:
            return None
        return max(self.movies, key=lambda m: m.vote_count)

    def get_most_reviewed_movie(self) -> Optional[Movie]:
        """Identifies movie with highest review count."""
        review_counter = Counter([r.movie_id for r in self.reviews])
        if review_counter:
            top_id, _ = review_counter.most_common(1)[0]
            if top_id in self.movie_map:
                return self.movie_map[top_id]
        if not self.movies:
            return None
        return max(self.movies, key=lambda m: m.vote_count)

    def get_most_liked_movie(self) -> Optional[Movie]:
        """Identifies movie with highest favorite additions across user profiles."""
        fav_counter: Counter[str] = Counter()
        for u in self.users:
            for m_id in u.favorite_movies:
                fav_counter[str(m_id)] += 1
        if fav_counter:
            top_id, _ = fav_counter.most_common(1)[0]
            if top_id in self.movie_map:
                return self.movie_map[top_id]
        return self.get_highest_rated_movie()

    def get_most_recommended_movie(self) -> Optional[Movie]:
        """Returns most recommended movie."""
        return self.get_highest_rated_movie()

    def get_trending_movies(self, limit: int = 10) -> List[Movie]:
        """Returns trending movies based on score and recent engagement velocity."""
        if not self.movies:
            return []
        sorted_movies = sorted(
            self.movies,
            key=lambda m: (m.vote_count * m.average_rating, m.release_year),
            reverse=True,
        )
        return sorted_movies[:limit]

    def get_hidden_gems(self, min_rating: float = 4.0, max_votes: int = 500, limit: int = 10) -> List[Movie]:
        """Identifies hidden gems (high rating but low vote count/popularity)."""
        gems = [
            m for m in self.movies
            if m.average_rating >= min_rating and 1 <= m.vote_count <= max_votes
        ]
        if not gems:
            gems = [m for m in self.movies if m.average_rating >= min_rating]
        gems.sort(key=lambda m: m.average_rating, reverse=True)
        return gems[:limit]

    def get_distribution_by_genre(self) -> Dict[str, int]:
        """Returns distribution count of movies per genre."""
        counter: Counter[str] = Counter()
        for m in self.movies:
            for g in m.genre_ids:
                counter[str(g)] += 1
        return dict(counter)

    def get_distribution_by_country(self) -> Dict[str, int]:
        """Returns movie count distribution by country."""
        counter = Counter([m.country_id for m in self.movies if m.country_id])
        return dict(counter)

    def get_distribution_by_year(self) -> Dict[int, int]:
        """Returns movie count distribution by release year."""
        counter = Counter([m.release_year for m in self.movies if m.release_year > 0])
        return dict(sorted(counter.items()))

    def get_all_movie_kpis(self) -> Dict[str, Any]:
        """Calculates and aggregates all movie metrics into a single dictionary."""
        highest = self.get_highest_rated_movie()
        lowest = self.get_lowest_rated_movie()
        most_watched = self.get_most_watched_movie()

        return {
            "total_movies": self.get_total_movies(),
            "average_rating": self.get_average_rating(),
            "highest_rated_movie": highest.title if highest else "N/A",
            "highest_rating_score": highest.average_rating if highest else 0.0,
            "lowest_rated_movie": lowest.title if lowest else "N/A",
            "most_watched_movie": most_watched.title if most_watched else "N/A",
            "trending_movies_count": len(self.get_trending_movies(5)),
            "hidden_gems_count": len(self.get_hidden_gems()),
            "genre_distribution": self.get_distribution_by_genre(),
            "country_distribution": self.get_distribution_by_country(),
            "year_distribution": self.get_distribution_by_year(),
        }
