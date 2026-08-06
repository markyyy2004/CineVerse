"""Similarity Engine aggregating all social, preference, and history signals for user pairs."""

from dataclasses import dataclass
from typing import Set, Dict, Any
from src.models.user import User

from src.recommendation.mutual_friends import MutualFriendsCalculator
from src.recommendation.genre_similarity import GenreSimilarityCalculator
from src.recommendation.actor_similarity import ActorSimilarityCalculator
from src.recommendation.director_similarity import DirectorSimilarityCalculator
from src.recommendation.movie_similarity import MovieSimilarityCalculator
from src.recommendation.community_similarity import CommunitySimilarityCalculator


@dataclass
class SimilarityBreakdown:
    """Dataclass holding raw feature overlap details between two users."""

    mutual_friends: Set[Any]
    shared_genres: Set[Any]
    shared_actors: Set[Any]
    shared_directors: Set[Any]
    shared_movies: Set[Any]
    shared_communities: Set[Any]
    same_country: bool
    same_language: bool

    def to_dict(self) -> Dict[str, Any]:
        """Converts similarity metrics to dictionary."""
        return {
            "mutual_friends_count": len(self.mutual_friends),
            "shared_genres_count": len(self.shared_genres),
            "shared_actors_count": len(self.shared_actors),
            "shared_directors_count": len(self.shared_directors),
            "shared_movies_count": len(self.shared_movies),
            "shared_communities_count": len(self.shared_communities),
            "same_country": self.same_country,
            "same_language": self.same_language,
        }


class SimilarityEngine:
    """Unified engine evaluating multi-dimensional similarity between User objects."""

    @staticmethod
    def calculate_similarity(user1: User, user2: User) -> SimilarityBreakdown:
        """Computes comprehensive SimilarityBreakdown between user1 and user2."""
        mutual_friends = MutualFriendsCalculator.calculate_mutual_friends(user1, user2)
        shared_genres = GenreSimilarityCalculator.calculate_shared_genres(user1, user2)
        shared_actors = ActorSimilarityCalculator.calculate_shared_actors(user1, user2)
        shared_directors = DirectorSimilarityCalculator.calculate_shared_directors(user1, user2)
        shared_movies = MovieSimilarityCalculator.calculate_shared_movies(user1, user2)
        shared_communities = CommunitySimilarityCalculator.calculate_shared_communities(user1, user2)

        same_country = str(user1.country).strip().lower() == str(user2.country).strip().lower() and bool(user1.country)
        same_language = str(user1.language).strip().lower() == str(user2.language).strip().lower() and bool(user1.language)

        return SimilarityBreakdown(
            mutual_friends=mutual_friends,
            shared_genres=shared_genres,
            shared_actors=shared_actors,
            shared_directors=shared_directors,
            shared_movies=shared_movies,
            shared_communities=shared_communities,
            same_country=same_country,
            same_language=same_language,
        )
