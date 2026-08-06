"""Recommendation package providing friend, movie, and community recommendation engines."""

from src.recommendation.engine import RecommendationEngine
from src.recommendation.recommendation_engine import FriendRecommendationEngine
from src.recommendation.people_you_may_know import PeopleYouMayKnowEngine, FriendRecommendation
from src.recommendation.similarity_engine import SimilarityEngine, SimilarityBreakdown
from src.recommendation.mutual_friends import MutualFriendsCalculator
from src.recommendation.genre_similarity import GenreSimilarityCalculator
from src.recommendation.actor_similarity import ActorSimilarityCalculator
from src.recommendation.director_similarity import DirectorSimilarityCalculator
from src.recommendation.movie_similarity import MovieSimilarityCalculator
from src.recommendation.community_similarity import CommunitySimilarityCalculator
from src.recommendation.scoring import ScoringEngine, ScoringWeights
from src.recommendation.ranking import RecommendationRankingEngine
from src.recommendation.recommendation_cache import RecommendationCache
from src.recommendation.recommendation_history import RecommendationHistory
from src.recommendation.recommendation_statistics import RecommendationStatistics

__all__ = [
    "RecommendationEngine",
    "FriendRecommendationEngine",
    "PeopleYouMayKnowEngine",
    "FriendRecommendation",
    "SimilarityEngine",
    "SimilarityBreakdown",
    "MutualFriendsCalculator",
    "GenreSimilarityCalculator",
    "ActorSimilarityCalculator",
    "DirectorSimilarityCalculator",
    "MovieSimilarityCalculator",
    "CommunitySimilarityCalculator",
    "ScoringEngine",
    "ScoringWeights",
    "RecommendationRankingEngine",
    "RecommendationCache",
    "RecommendationHistory",
    "RecommendationStatistics",
]
