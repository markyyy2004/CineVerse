"""Hybrid Recommendation Engine fusing collaborative, content-based, and heuristic strategies."""

from typing import List, Dict, Tuple, Optional
from src.models.user import User
from src.models.movie import Movie

from src.recommendation.movie_recommendation.collaborative_filtering import CollaborativeFilteringRecommender
from src.recommendation.movie_recommendation.content_based_filtering import ContentBasedFilteringRecommender
from src.recommendation.movie_recommendation.genre_recommendation import GenreRecommender
from src.recommendation.movie_recommendation.actor_recommendation import ActorRecommender
from src.recommendation.movie_recommendation.director_recommendation import DirectorRecommender
from src.recommendation.movie_recommendation.community_recommendation import CommunityRecommender
from src.recommendation.movie_recommendation.trending_movies import TrendingMoviesRecommender
from src.recommendation.movie_recommendation.popularity_recommendation import PopularityRecommender

from src.recommendation.movie_recommendation.recommendation_scoring import MovieScoringEngine, HybridStrategyWeights
from src.recommendation.movie_recommendation.recommendation_ranking import MovieRecommendationRankingEngine
from src.recommendation.movie_recommendation.recommendation_explainer import RecommendationExplainer


class HybridRecommender:
    """Fuses 8 recommendation strategies to compute personalized movie recommendations."""

    def __init__(
        self,
        users: List[User],
        movies: List[Movie],
        weights: Optional[HybridStrategyWeights] = None,
    ):
        self.users = users
        self.movies = movies
        self.movies_by_id: Dict[str, Movie] = {str(m.movie_id): m for m in movies}

        self.collab_rec = CollaborativeFilteringRecommender(users, movies)
        self.content_rec = ContentBasedFilteringRecommender(movies)
        self.genre_rec = GenreRecommender(movies)
        self.actor_rec = ActorRecommender(movies)
        self.director_rec = DirectorRecommender(movies)
        self.community_rec = CommunityRecommender(users, movies)
        self.trending_rec = TrendingMoviesRecommender(movies)
        self.popularity_rec = PopularityRecommender(movies)

        self.scoring_engine = MovieScoringEngine(weights)

    def recommend(
        self,
        target_user: User,
        limit: int = 20,
    ) -> List[Tuple[Movie, float, Dict[str, float], List[str]]]:
        """Runs all 8 strategies, fuses scores, generates explanations, and ranks candidates."""
        # 1. Run each strategy independently
        collab_scores = self.collab_rec.recommend(target_user)
        content_scores = self.content_rec.recommend(target_user)
        genre_scores = self.genre_rec.recommend(target_user)
        actor_scores = self.actor_rec.recommend(target_user)
        director_scores = self.director_rec.recommend(target_user)
        community_scores = self.community_rec.recommend(target_user)
        trending_scores = self.trending_rec.recommend(target_user)
        popularity_scores = self.popularity_rec.recommend(target_user)

        # 2. Collect candidate movie IDs
        all_candidate_ids = (
            set(collab_scores.keys())
            | set(content_scores.keys())
            | set(genre_scores.keys())
            | set(actor_scores.keys())
            | set(director_scores.keys())
            | set(community_scores.keys())
            | set(trending_scores.keys())
            | set(popularity_scores.keys())
        )

        # Filter out already watched movies
        watched_set = {str(m) for m in target_user.watched_movies}
        candidate_ids = [m_id for m_id in all_candidate_ids if m_id not in watched_set]

        # 3. Score candidates using strategy fusion
        scored_candidates = []
        for m_id in candidate_ids:
            movie = self.movies_by_id.get(m_id)
            if not movie:
                continue

            strat_scores = {
                "collaborative": collab_scores.get(m_id, 0.0),
                "content": content_scores.get(m_id, 0.0),
                "genre": genre_scores.get(m_id, 0.0),
                "actor": actor_scores.get(m_id, 0.0),
                "director": director_scores.get(m_id, 0.0),
                "community": community_scores.get(m_id, 0.0),
                "trending": trending_scores.get(m_id, 0.0),
                "popularity": popularity_scores.get(m_id, 0.0),
            }

            fused_score = self.scoring_engine.fuse_scores(strat_scores)
            reasons = RecommendationExplainer.generate_reasons(target_user, movie, strat_scores)
            scored_candidates.append((movie, fused_score, strat_scores, reasons))

        # 4. Rank candidates deterministically
        ranked = MovieRecommendationRankingEngine.rank_candidates(scored_candidates)
        return ranked[:limit]
