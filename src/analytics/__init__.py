"""Analytics package for CineVerse platform Business Intelligence and Reporting."""

from src.analytics.analytics_engine import AnalyticsEngine
from src.analytics.dashboard import Dashboard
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
from src.analytics.report_generator import ReportGenerator
from src.analytics.chart_generator import ChartGenerator
from src.analytics.export_manager import ExportManager
from src.analytics.analytics_cache import AnalyticsCache
from src.analytics.analytics_history import AnalyticsHistory

__all__ = [
    "AnalyticsEngine",
    "Dashboard",
    "UserAnalytics",
    "MovieAnalytics",
    "ActorAnalytics",
    "DirectorAnalytics",
    "CommunityAnalytics",
    "RecommendationAnalytics",
    "SearchAnalytics",
    "RatingAnalytics",
    "ReviewAnalytics",
    "GrowthAnalytics",
    "TrendDetectionEngine",
    "LeaderboardManager",
    "ReportGenerator",
    "ChartGenerator",
    "ExportManager",
    "AnalyticsCache",
    "AnalyticsHistory",
]
