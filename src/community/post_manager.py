"""Post data model and manager for community discussions."""

import time
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional


@dataclass
class Post:
    """Represents a discussion post in a community."""

    post_id: str
    community_id: str
    author_id: str
    title: str
    content: str
    likes: List[str] = field(default_factory=list)
    pinned: bool = False
    created_at: float = field(default_factory=time.time)

    def to_dict(self) -> Dict[str, Any]:
        """Converts Post instance to dictionary."""
        return {
            "post_id": self.post_id,
            "community_id": self.community_id,
            "author_id": self.author_id,
            "title": self.title,
            "content": self.content,
            "likes_count": len(self.likes),
            "pinned": self.pinned,
            "created_at": self.created_at,
        }


class PostManager:
    """Manages community discussion posts."""

    def __init__(self):
        self._posts: Dict[str, Post] = {}

    def create_post(
        self,
        community_id: str,
        author_id: str,
        title: str,
        content: str,
        post_id: Optional[str] = None,
    ) -> Post:
        p_id = post_id or f"POST-{int(time.time()*1000)}"
        post = Post(
            post_id=p_id,
            community_id=str(community_id),
            author_id=str(author_id),
            title=title,
            content=content,
        )
        self._posts[p_id] = post
        return post

    def get_post(self, post_id: str) -> Optional[Post]:
        return self._posts.get(post_id)

    def get_community_posts(self, community_id: str) -> List[Post]:
        c_id_str = str(community_id)
        posts = [p for p in self._posts.values() if str(p.community_id) == c_id_str]
        posts.sort(key=lambda p: (not p.pinned, -p.created_at))
        return posts

    def like_post(self, post_id: str, user_id: str) -> bool:
        post = self.get_post(post_id)
        if not post:
            return False
        u_str = str(user_id)
        if u_str not in post.likes:
            post.likes.append(u_str)
        else:
            post.likes.remove(u_str)
        return True

    def pin_post(self, post_id: str, pin: bool = True) -> bool:
        post = self.get_post(post_id)
        if not post:
            return False
        post.pinned = pin
        return True
