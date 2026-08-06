"""Community Manager handling community lifecycle and membership operations."""

from typing import List, Dict, Optional, Any
from src.models.community import Community
from src.community.community_utils import logger


class CommunityManager:
    """Manages community CRUD operations, member joining/leaving, and administrative controls."""

    def __init__(self, communities: Optional[List[Community]] = None):
        self._communities: Dict[str, Community] = {}
        if communities:
            for c in communities:
                self._communities[str(c.community_id)] = c

    def set_communities(self, communities: List[Community]) -> None:
        self._communities = {str(c.community_id): c for c in communities}

    def create_community(
        self,
        name: str,
        description: str,
        creator_id: str,
        topic_genre_id: Optional[str] = None,
        category: str = "General",
        community_id: Optional[str] = None,
    ) -> Community:
        c_id = community_id or f"COMM-{len(self._communities) + 1}"
        comm = Community(
            community_id=c_id,
            name=name,
            description=description,
            creator_id=str(creator_id),
            topic_genre_id=topic_genre_id,
            category=category,
        )
        self._communities[c_id] = comm
        logger.info(f"CommunityManager: Created community '{name}' (ID: {c_id})")
        return comm

    def get_community(self, community_id: str) -> Optional[Community]:
        return self._communities.get(str(community_id))

    def delete_community(self, community_id: str) -> bool:
        c_id_str = str(community_id)
        if c_id_str in self._communities:
            del self._communities[c_id_str]
            logger.info(f"CommunityManager: Deleted community ID '{c_id_str}'")
            return True
        return False

    def join_community(self, community_id: str, user_id: str) -> bool:
        comm = self.get_community(community_id)
        if not comm:
            return False
        u_str = str(user_id)
        if u_str not in [str(m) for m in comm.members]:
            comm.members.append(u_str)
            comm.member_count = len(comm.members)
            logger.info(f"CommunityManager: User '{u_str}' joined community '{comm.name}'")
            return True
        return False

    def leave_community(self, community_id: str, user_id: str) -> bool:
        comm = self.get_community(community_id)
        if not comm:
            return False
        u_str = str(user_id)
        if u_str in [str(m) for m in comm.members]:
            comm.members.remove(u_str)
            comm.member_count = max(0, len(comm.members))
            logger.info(f"CommunityManager: User '{u_str}' left community '{comm.name}'")
            return True
        return False

    def get_members(self, community_id: str) -> List[str]:
        comm = self.get_community(community_id)
        return comm.members if comm else []

    def assign_moderator(self, community_id: str, user_id: str) -> bool:
        comm = self.get_community(community_id)
        if not comm:
            return False
        u_str = str(user_id)
        if u_str not in comm.moderators:
            comm.moderators.append(u_str)
            return True
        return False
