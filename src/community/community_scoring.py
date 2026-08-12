"""Configurable scoring engine for community recommendations."""

from dataclasses import dataclass
from typing import Optional
from src.community.community_similarity import CommunitySimilarityBreakdown


@dataclass
class CommunityScoringWeights:
    """Configurable weights for community recommendation signals."""

    genre_weight: float = 10.0
    actor_weight: float = 8.0
    director_weight: float = 8.0
    movie_weight: float = 6.0
    friend_member_weight: float = 7.0
    country_weight: float = 2.0
    language_weight: float = 2.0
    trending_bonus: float = 5.0


class CommunityScoringEngine:
    """Calculates weighted similarity score between a user and a community candidate."""

    def __init__(self, weights: Optional[CommunityScoringWeights] = None):
        self.weights = weights if isinstance(weights, CommunityScoringWeights) else CommunityScoringWeights()

    def calculate_score(self, breakdown: CommunitySimilarityBreakdown, is_trending: bool = False) -> float:
        score = 0.0

        score += len(breakdown.shared_genres) * self.weights.genre_weight
        score += len(breakdown.shared_actors) * self.weights.actor_weight
        score += len(breakdown.shared_directors) * self.weights.director_weight
        score += len(breakdown.shared_movies) * self.weights.movie_weight
        score += len(breakdown.friend_members) * self.weights.friend_member_weight

        if breakdown.same_country:
            score += self.weights.country_weight
        if breakdown.same_language:
            score += self.weights.language_weight
        if is_trending:
            score += self.weights.trending_bonus

        return round(score, 2)
