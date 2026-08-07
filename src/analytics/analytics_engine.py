"""Master Analytics Engine for computing platform metrics, trends, and reports."""

import time
from pathlib import Path
from typing import List, Dict, Any, Optional

from src.models.user import User
from src.models.movie import Movie
from src.models.actor import Actor
from src.models.director import Director
from src.models.community import Community
from src.models.review import Review
from src.models.rating import Rating

from src.analytics.user_analytics import UserAnalytics
from src.analytics.movie_analytics import MovieAnalytics
from src.analytics.actor_analytics import ActorAnalytics
from src.analytics.director_analytics import DirectorAnalytics
from src.analytics.community_analytics import CommunityAnalytics
from src.analytics.recommendation_analytics import RecommendationAnalytics
from src.analytics.search_analytics import SearchAnalytics
from src.analytics.rating_analytics import RatingAnalytics
from src.analytics.review_analytics import ReviewAnalytics
from src.analytics.growth_analytics import GrowthAnalytics
from src.analytics.trend_detection import TrendDetectionEngine
from src.analytics.leaderboard import LeaderboardManager

from src.analytics.analytics_cache import AnalyticsCache, default_cache
from src.analytics.analytics_history import AnalyticsHistory
from src.analytics.report_generator import ReportGenerator
from src.analytics.chart_generator import ChartGenerator
from src.analytics.export_manager import ExportManager
from src.utilities.logger import setup_logger

# Dedicated analytics log file
analytics_log_file = Path("logs/analytics.log")
logger = setup_logger("analytics_engine", log_file=analytics_log_file)


class AnalyticsEngine:
    """Core Business Intelligence & Analytics Engine for CineVerse."""

    def __init__(
        self,
        users: Optional[List[User]] = None,
        movies: Optional[List[Movie]] = None,
        actors: Optional[List[Actor]] = None,
        directors: Optional[List[Director]] = None,
        communities: Optional[List[Community]] = None,
        reviews: Optional[List[Review]] = None,
        ratings: Optional[List[Rating]] = None,
        cache_ttl: int = 300,
    ):
        """Initializes AnalyticsEngine with platform data entities.
        
        Args:
            users: List of User domain objects.
            movies: List of Movie domain objects.
            actors: List of Actor domain objects.
            directors: List of Director domain objects.
            communities: List of Community domain objects.
            reviews: List of Review domain objects.
            ratings: List of Rating domain objects.
            cache_ttl: Cache TTL in seconds.
        """
        self.users = users or []
        self.movies = movies or []
        self.actors = actors or []
        self.directors = directors or []
        self.communities = communities or []
        self.reviews = reviews or []
        self.ratings = ratings or []

        self.cache = AnalyticsCache(default_ttl_seconds=cache_ttl)
        self.history = AnalyticsHistory()
        self.report_generator = ReportGenerator()
        self.chart_generator = ChartGenerator()
        self.export_manager = ExportManager()

        # Initialize sub-analyzers
        self._init_sub_analytics()
        logger.info("AnalyticsEngine initialized with dataset entities.")

    def _init_sub_analytics(self) -> None:
        """Instantiates all specialized sub-analytics objects."""
        self.user_analytics = UserAnalytics(self.users)
        self.movie_analytics = MovieAnalytics(self.movies, self.users, self.reviews, self.ratings)
        self.actor_analytics = ActorAnalytics(self.actors, self.movies, self.users)
        self.director_analytics = DirectorAnalytics(self.directors, self.movies, self.users, self.reviews)
        self.community_analytics = CommunityAnalytics(self.communities)
        self.recommendation_analytics = RecommendationAnalytics(movies=self.movies, users=self.users)
        self.search_analytics = SearchAnalytics()
        self.rating_analytics = RatingAnalytics(self.ratings, self.movies, self.users)
        self.review_analytics = ReviewAnalytics(self.reviews, self.movies, self.users)
        self.growth_analytics = GrowthAnalytics(self.users, self.communities, self.movies, self.reviews, self.ratings)
        self.trend_engine = TrendDetectionEngine(self.movies, self.actors, self.directors, self.communities)
        self.leaderboard_manager = LeaderboardManager(
            self.users, self.movies, self.actors, self.directors, self.communities, self.reviews
        )

    def compute_all_metrics(self) -> Dict[str, Any]:
        """Calculates and aggregates complete platform BI metrics dictionary."""
        cached_summary = self.cache.get("full_platform_summary")
        if cached_summary:
            return cached_summary

        start_time = time.time()
        summary = {
            "timestamp": time.time(),
            "user": self.user_analytics.get_all_user_kpis(),
            "movie": self.movie_analytics.get_all_movie_kpis(),
            "actor": self.actor_analytics.get_all_actor_kpis(),
            "director": self.director_analytics.get_all_director_kpis(),
            "community": self.community_analytics.get_all_community_kpis(),
            "recommendation": self.recommendation_analytics.get_all_recommendation_kpis(),
            "search": self.search_analytics.get_all_search_kpis(),
            "rating": self.rating_analytics.get_all_rating_kpis(),
            "review": self.review_analytics.get_all_review_kpis(),
            "growth": self.growth_analytics.get_growth_summary(),
            "trends": self.trend_engine.detect_all_trends(),
            "leaderboards": self.leaderboard_manager.get_all_leaderboards(5),
        }

        exec_time = round(time.time() - start_time, 4)
        summary["execution_time_seconds"] = exec_time
        logger.info(f"Dashboard Generated | Execution Time {exec_time} seconds")

        self.cache.set("full_platform_summary", summary)
        return summary

    def get_trending_movies(self, limit: int = 10) -> List[Movie]:
        """Backward compatibility interface for Phase 4 AnalyticsEngine interface."""
        return self.movie_analytics.get_trending_movies(limit)

    def get_most_active_users(self, limit: int = 10) -> List[User]:
        """Backward compatibility interface."""
        sorted_users = sorted(
            self.users,
            key=lambda u: (len(u.watched_movies) + len(u.ratings) + len(u.reviews)),
            reverse=True,
        )
        return sorted_users[:limit]

    def get_genre_demographics(self) -> Dict[str, int]:
        """Backward compatibility interface."""
        return self.movie_analytics.get_distribution_by_genre()

    def generate_dashboard_reports_and_charts(self) -> Dict[str, Any]:
        """Generates all reports, charts, and exports, logging metrics to logs/analytics.log."""
        summary = self.compute_all_metrics()
        reports = self.report_generator.generate_all_reports(summary)
        charts = self.chart_generator.generate_all_dashboard_charts(summary)

        # Record history snapshot
        self.history.record_snapshot(summary)

        logger.info(f"Reports Generated {len(reports)}")
        logger.info(f"Charts Generated {len(charts)}")

        return {
            "summary": summary,
            "reports_count": len(reports),
            "charts_count": len(charts),
            "execution_time_seconds": summary.get("execution_time_seconds", 0.0),
        }
