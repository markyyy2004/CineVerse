"""Community package providing community management, social feed, discussions, and recommendations."""

from src.community.community_engine import CommunityEngine
from src.community.community_manager import CommunityManager
from src.community.community_service import CommunityService
from src.community.community_recommendation import CommunityRecommendationEngine, CommunityRecommendation
from src.community.community_similarity import CommunitySimilarityCalculator, CommunitySimilarityBreakdown
from src.community.community_scoring import CommunityScoringEngine, CommunityScoringWeights
from src.community.community_ranking import CommunityRankingEngine
from src.community.community_search import CommunitySearch
from src.community.community_feed import CommunityFeedEngine, FeedItem
from src.community.trending_communities import TrendingCommunities
from src.community.discussion_manager import DiscussionManager
from src.community.post_manager import PostManager, Post
from src.community.comment_manager import CommentManager, Comment
from src.community.notification_service import NotificationService, Notification
from src.community.community_analytics import CommunityAnalytics
from src.community.community_statistics import CommunityStatistics
from src.community.community_cache import CommunityCache
from src.community.community_history import CommunityHistory

__all__ = [
    "CommunityEngine",
    "CommunityManager",
    "CommunityService",
    "CommunityRecommendationEngine",
    "CommunityRecommendation",
    "CommunitySimilarityCalculator",
    "CommunitySimilarityBreakdown",
    "CommunityScoringEngine",
    "CommunityScoringWeights",
    "CommunityRankingEngine",
    "CommunitySearch",
    "CommunityFeedEngine",
    "FeedItem",
    "TrendingCommunities",
    "DiscussionManager",
    "PostManager",
    "Post",
    "CommentManager",
    "Comment",
    "NotificationService",
    "Notification",
    "CommunityAnalytics",
    "CommunityStatistics",
    "CommunityCache",
    "CommunityHistory",
]
