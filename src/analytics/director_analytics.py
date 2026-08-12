"""Director analytics computation module for CineVerse platform."""

from typing import List, Dict, Any, Optional
from collections import Counter

from src.models.director import Director
from src.models.movie import Movie
from src.models.user import User
from src.models.review import Review
from src.analytics.analytics_utils import calculate_mean
from src.utilities.logger import setup_logger

logger = setup_logger(__name__)


class DirectorAnalytics:
    """Computes metrics, ratings, and rankings for film directors."""

    def __init__(
        self,
        directors: List[Director],
        movies: Optional[List[Movie]] = None,
        users: Optional[List[User]] = None,
        reviews: Optional[List[Review]] = None,
    ):
        """Initializes DirectorAnalytics instance.
        
        Args:
            directors: List of Director domain objects.
            movies: List of Movie domain objects.
            users: List of User domain objects.
            reviews: List of Review domain objects.
        """
        self.directors = directors
        self.director_map = {d.director_id: d for d in directors}
        self.movies = movies or []
        self.users = users or []
        self.reviews = reviews or []

        # Precompute director movies
        self.director_movies: Dict[str, List[Movie]] = {}
        for m in self.movies:
            d_str = str(m.director_id)
            if d_str not in self.director_movies:
                self.director_movies[d_str] = []
            self.director_movies[d_str].append(m)

    def get_most_popular_director(self) -> Optional[Director]:
        """Identifies most popular director by user favorites and movie votes."""
        fav_counter: Counter[str] = Counter()
        for u in self.users:
            for d_id in u.favorite_directors:
                fav_counter[str(d_id)] += 1

        if fav_counter:
            top_id, _ = fav_counter.most_common(1)[0]
            if top_id in self.director_map:
                return self.director_map[top_id]

        if not self.directors:
            return None
        return max(self.directors, key=lambda d: len(self.director_movies.get(str(d.director_id), [])))

    def get_highest_rated_director(self) -> Optional[Director]:
        """Returns director with highest average rating across their filmography."""
        best_director: Optional[Director] = None
        best_rating = -1.0

        for director in self.directors:
            movies = self.director_movies.get(str(director.director_id), [])
            ratings = [m.average_rating for m in movies if m.average_rating > 0]
            if ratings:
                avg = calculate_mean(ratings)
                if avg > best_rating:
                    best_rating = avg
                    best_director = director

        return best_director or (self.directors[0] if self.directors else None)

    def get_most_watched_director(self) -> Optional[Director]:
        """Identifies director with highest aggregate movie watches."""
        if not self.directors:
            return None
        return max(
            self.directors,
            key=lambda d: sum(m.vote_count for m in self.director_movies.get(str(d.director_id), []))
        )

    def get_top_directors_by_reviews(self, limit: int = 5) -> List[Dict[str, Any]]:
        """Ranks directors by total review count on their movies."""
        movie_review_counts = Counter([r.movie_id for r in self.reviews])
        results = []

        for d in self.directors:
            movies = self.director_movies.get(str(d.director_id), [])
            rev_count = sum(movie_review_counts[m.movie_id] for m in movies)
            results.append({
                "director_id": d.director_id,
                "name": d.name,
                "review_count": rev_count,
            })

        results.sort(key=lambda x: int(str(x["review_count"])), reverse=True)
        return results[:limit]

    def get_top_directors_by_ratings(self, limit: int = 5) -> List[Dict[str, Any]]:
        """Ranks directors by mean average rating score."""
        results = []
        for d in self.directors:
            movies = self.director_movies.get(str(d.director_id), [])
            ratings = [m.average_rating for m in movies if m.average_rating > 0]
            avg_rating = round(calculate_mean(ratings), 2) if ratings else 0.0
            results.append({
                "director_id": d.director_id,
                "name": d.name,
                "movie_count": len(movies),
                "average_rating": avg_rating,
            })

        results.sort(key=lambda x: (x["average_rating"], x["movie_count"]), reverse=True)
        return results[:limit]

    def get_all_director_kpis(self) -> Dict[str, Any]:
        """Calculates and aggregates all director metrics."""
        most_pop = self.get_most_popular_director()
        highest_rated = self.get_highest_rated_director()
        most_watched = self.get_most_watched_director()

        return {
            "total_directors": len(self.directors),
            "most_popular_director": most_pop.name if most_pop else "N/A",
            "highest_rated_director": highest_rated.name if highest_rated else "N/A",
            "most_watched_director": most_watched.name if most_watched else "N/A",
            "top_directors_by_reviews": self.get_top_directors_by_reviews(5),
            "top_directors_by_ratings": self.get_top_directors_by_ratings(5),
        }
