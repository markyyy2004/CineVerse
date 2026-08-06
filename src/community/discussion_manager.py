"""Discussion Manager unifying post and comment operations."""

from typing import List, Optional
from src.community.post_manager import PostManager, Post
from src.community.comment_manager import CommentManager, Comment


class DiscussionManager:
    """Master discussion controller for community posts and comments."""

    def __init__(self):
        self.post_manager = PostManager()
        self.comment_manager = CommentManager()

    def create_post(self, community_id: str, author_id: str, title: str, content: str) -> Post:
        return self.post_manager.create_post(community_id, author_id, title, content)

    def get_community_posts(self, community_id: str) -> List[Post]:
        return self.post_manager.get_community_posts(community_id)

    def like_post(self, post_id: str, user_id: str) -> bool:
        return self.post_manager.like_post(post_id, user_id)

    def pin_post(self, post_id: str, pin: bool = True) -> bool:
        return self.post_manager.pin_post(post_id, pin)

    def add_comment(self, post_id: str, author_id: str, content: str, parent_id: Optional[str] = None) -> Comment:
        return self.comment_manager.add_comment(post_id, author_id, content, parent_id)

    def get_post_comments(self, post_id: str) -> List[Comment]:
        return self.comment_manager.get_post_comments(post_id)
