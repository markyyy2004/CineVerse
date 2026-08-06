"""Movie recommendation package providing collaborative, content-based, and hybrid algorithms."""

from src.recommendation.movie_recommendation.movie_recommendation_engine import MovieRecommendationEngine, MovieRecommendation
from src.recommendation.movie_recommendation.collaborative_filtering import CollaborativeFilteringRecommender
from src.recommendation.movie_recommendation.content_based_filtering import ContentBasedFilteringRecommender
from src.recommendation.movie_recommendation.hybrid_recommendation import HybridRecommender
from src.recommendation.movie_recommendation.genre_recommendation import GenreRecommender
from src.recommendation.movie_recommendation.actor_recommendation import ActorRecommender
from src.recommendation.movie_recommendation.director_recommendation import DirectorRecommender
from src.recommendation.movie_recommendation.community_recommendation import CommunityRecommender
from src.recommendation.movie_recommendation.trending_movies import TrendingMoviesRecommender
from src.recommendation.movie_recommendation.popularity_recommendation import PopularityRecommender
from src.recommendation.movie_recommendation.recommendation_scoring import MovieScoringEngine, HybridStrategyWeights
from src.recommendation.movie_recommendation.recommendation_ranking import MovieRecommendationRankingEngine
from src.recommendation.movie_recommendation.recommendation_explainer import RecommendationExplainer
from src.recommendation.movie_recommendation.recommendation_cache import MovieRecommendationCache
from src.recommendation.movie_recommendation.recommendation_history import MovieRecommendationHistory
from src.recommendation.movie_recommendation.recommendation_statistics import MovieRecommendationStatistics

__all__ = [
    "MovieRecommendationEngine",
    "MovieRecommendation",
    "CollaborativeFilteringRecommender",
    "ContentBasedFilteringRecommender",
    "HybridRecommender",
    "GenreRecommender",
    "ActorRecommender",
    "DirectorRecommender",
    "CommunityRecommender",
    "TrendingMoviesRecommender",
    "PopularityRecommender",
    "MovieScoringEngine",
    "HybridStrategyWeights",
    "MovieRecommendationRankingEngine",
    "RecommendationExplainer",
    "MovieRecommendationCache",
    "MovieRecommendationHistory",
    "MovieRecommendationStatistics",
]
