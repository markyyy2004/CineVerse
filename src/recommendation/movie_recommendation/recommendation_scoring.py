"""Configurable strategy weights and fusion scoring for hybrid movie recommendations."""

from dataclasses import dataclass
from typing import Dict, Optional, Any


@dataclass
class HybridStrategyWeights:
    """Configurable weights for multi-strategy recommendation fusion."""

    collaborative: float = 0.35
    content_based: float = 0.25
    genre: float = 0.15
    actor: float = 0.10
    director: float = 0.05
    community: float = 0.05
    trending: float = 0.05

    def normalize(self) -> "HybridStrategyWeights":
        """Normalizes weights so they sum to 1.0."""
        total = (
            self.collaborative
            + self.content_based
            + self.genre
            + self.actor
            + self.director
            + self.community
            + self.trending
        )
        if total <= 0:
            return HybridStrategyWeights()
        return HybridStrategyWeights(
            collaborative=self.collaborative / total,
            content_based=self.content_based / total,
            genre=self.genre / total,
            actor=self.actor / total,
            director=self.director / total,
            community=self.community / total,
            trending=self.trending / total,
        )


class MovieScoringEngine:
    """Fuses multi-strategy scores into a single numerical recommendation score."""

    def __init__(self, weights: Optional[HybridStrategyWeights] = None):
        self.weights = weights.normalize() if isinstance(weights, HybridStrategyWeights) else HybridStrategyWeights().normalize()

    def fuse_scores(self, strategy_scores: Dict[str, float]) -> float:
        """Calculates total weighted hybrid score."""
        collab_score = strategy_scores.get("collaborative", 0.0) * self.weights.collaborative
        content_score = strategy_scores.get("content", 0.0) * self.weights.content_based
        genre_score = strategy_scores.get("genre", 0.0) * self.weights.genre
        actor_score = strategy_scores.get("actor", 0.0) * self.weights.actor
        director_score = strategy_scores.get("director", 0.0) * self.weights.director
        comm_score = strategy_scores.get("community", 0.0) * self.weights.community
        trend_score = strategy_scores.get("trending", 0.0) * self.weights.trending

        total_score = (
            collab_score
            + content_score
            + genre_score
            + actor_score
            + director_score
            + comm_score
            + trend_score
        )

        return round(total_score, 2)
