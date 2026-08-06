"""Social Feed Engine constructing personalized activity timelines for users."""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
import time
from src.models.user import User
from src.models.community import Community
from src.community.discussion_manager import DiscussionManager, Post


@dataclass
class FeedItem:
    """Represents a single item in a user's social timeline feed."""

    item_id: str
    item_type: str  # 'post', 'review', 'recommendation', 'announcement'
    title: str
    content: str
    author: str
    timestamp: float = field(default_factory=time.time)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "item_id": self.item_id,
            "item_type": self.item_type,
            "title": self.title,
            "content": self.content,
            "author": self.author,
            "timestamp": self.timestamp,
            "metadata": self.metadata,
        }


class CommunityFeedEngine:
    """Generates personalized social activity feed timelines for CineVerse members."""

    def __init__(self, discussion_manager: DiscussionManager):
        self.discussion_manager = discussion_manager

    def generate_feed(
        self,
        user: User,
        user_communities: List[Community],
        limit: int = 20,
    ) -> List[FeedItem]:
        feed_items: List[FeedItem] = []

        # 1. Fetch posts from joined communities
        for comm in user_communities:
            posts = self.discussion_manager.get_community_posts(comm.community_id)
            for p in posts:
                item = FeedItem(
                    item_id=p.post_id,
                    item_type="post",
                    title=f"[{comm.name}] {p.title}",
                    content=p.content,
                    author=p.author_id,
                    timestamp=p.created_at,
                    metadata={"community_id": comm.community_id, "likes": len(p.likes)},
                )
                feed_items.append(item)

        # Sort timeline by timestamp descending
        feed_items.sort(key=lambda x: x.timestamp, reverse=True)
        return feed_items[:limit]
