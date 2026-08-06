"""Community Service orchestrating community business logic."""

from typing import List, Optional, Dict, Any
from src.models.user import User
from src.models.community import Community
from src.community.community_manager import CommunityManager
from src.community.discussion_manager import DiscussionManager, Post, Comment
from src.community.notification_service import NotificationService, Notification
from src.community.community_feed import CommunityFeedEngine, FeedItem
from src.community.community_utils import logger


class CommunityService:
    """Business service integrating community management, discussions, feeds, and notifications."""

    def __init__(self, communities: Optional[List[Community]] = None):
        self.community_manager = CommunityManager(communities)
        self.discussion_manager = DiscussionManager()
        self.notification_service = NotificationService()
        self.feed_engine = CommunityFeedEngine(self.discussion_manager)

    def set_communities(self, communities: List[Community]) -> None:
        self.community_manager.set_communities(communities)

    def create_community(
        self,
        name: str,
        description: str,
        creator_id: str,
        topic_genre_id: Optional[str] = None,
        category: str = "General",
    ) -> Community:
        return self.community_manager.create_community(name, description, creator_id, topic_genre_id, category)

    def join_community(self, community_id: str, user: User) -> bool:
        success = self.community_manager.join_community(community_id, user.id)
        if success:
            u_str = str(user.id)
            if community_id not in [str(c) for c in user.joined_communities]:
                user.joined_communities.append(community_id)

            # Notify friends
            for f_id in user.friends:
                comm = self.community_manager.get_community(community_id)
                c_name = comm.name if comm else community_id
                self.notification_service.send_notification(
                    recipient_id=str(f_id),
                    title="Friend Joined Community",
                    message=f"Your friend @{user.username} joined {c_name}!",
                )
        return success

    def leave_community(self, community_id: str, user: User) -> bool:
        success = self.community_manager.leave_community(community_id, user.id)
        if success:
            c_str = str(community_id)
            if c_str in [str(c) for c in user.joined_communities]:
                user.joined_communities = [c for c in user.joined_communities if str(c) != c_str]
        return success

    def create_discussion(self, community_id: str, author_id: str, title: str, content: str) -> Post:
        post = self.discussion_manager.create_post(community_id, author_id, title, content)
        logger.info(f"CommunityService: User '{author_id}' created post '{title}' in community '{community_id}'")
        return post

    def get_user_feed(self, user: User, limit: int = 20) -> List[FeedItem]:
        user_comms = [
            self.community_manager.get_community(c)
            for c in user.joined_communities
            if self.community_manager.get_community(c) is not None
        ]
        return self.feed_engine.generate_feed(user, user_comms, limit=limit)
