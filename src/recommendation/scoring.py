"""Configurable scoring engine computing weighted numerical affinity scores."""

from dataclasses import dataclass
from typing import Optional
from src.recommendation.similarity_engine import SimilarityBreakdown


@dataclass
class ScoringWeights:
    """Configurable scoring weights for recommendation signals."""

    mutual_friend_weight: float = 8.0
    genre_weight: float = 6.0
    actor_weight: float = 7.0
    director_weight: float = 7.0
    movie_weight: float = 3.0
    community_weight: float = 5.0
    country_weight: float = 2.0
    language_weight: float = 2.0


class ScoringEngine:
    """Computes total similarity affinity score based on configured signal weights."""

    def __init__(self, weights: Optional[ScoringWeights] = None):
        """Initializes engine with optional custom weights."""
        self.weights = weights if isinstance(weights, ScoringWeights) else ScoringWeights()

    def calculate_score(self, breakdown: SimilarityBreakdown) -> float:
        """Calculates total weighted numerical recommendation score."""
        score = 0.0

        score += len(breakdown.mutual_friends) * self.weights.mutual_friend_weight
        score += len(breakdown.shared_genres) * self.weights.genre_weight
        score += len(breakdown.shared_actors) * self.weights.actor_weight
        score += len(breakdown.shared_directors) * self.weights.director_weight
        score += len(breakdown.shared_movies) * self.weights.movie_weight
        score += len(breakdown.shared_communities) * self.weights.community_weight

        if breakdown.same_country:
            score += self.weights.country_weight

        if breakdown.same_language:
            score += self.weights.language_weight

        return round(score, 2)
