"""Comment data model and manager for discussion posts."""

import time
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional


@dataclass
class Comment:
    """Represents a comment or reply under a post."""

    comment_id: str
    post_id: str
    author_id: str
    content: str
    parent_id: Optional[str] = None
    likes: List[str] = field(default_factory=list)
    created_at: float = field(default_factory=time.time)

    def to_dict(self) -> Dict[str, Any]:
        """Converts Comment to dictionary."""
        return {
            "comment_id": self.comment_id,
            "post_id": self.post_id,
            "author_id": self.author_id,
            "content": self.content,
            "parent_id": self.parent_id,
            "likes_count": len(self.likes),
            "created_at": self.created_at,
        }


class CommentManager:
    """Manages comments and replies under posts."""

    def __init__(self):
        self._comments: Dict[str, Comment] = {}

    def add_comment(
        self,
        post_id: str,
        author_id: str,
        content: str,
        parent_id: Optional[str] = None,
        comment_id: Optional[str] = None,
    ) -> Comment:
        c_id = comment_id or f"CMT-{int(time.time()*1000)}"
        comment = Comment(
            comment_id=c_id,
            post_id=str(post_id),
            author_id=str(author_id),
            content=content,
            parent_id=parent_id,
        )
        self._comments[c_id] = comment
        return comment

    def get_post_comments(self, post_id: str) -> List[Comment]:
        p_id_str = str(post_id)
        comments = [c for c in self._comments.values() if str(c.post_id) == p_id_str]
        comments.sort(key=lambda c: c.created_at)
        return comments
