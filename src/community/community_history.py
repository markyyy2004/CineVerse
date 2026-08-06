"""Community action history tracker."""

import time
from dataclasses import dataclass, field
from typing import List, Dict, Any
from src.community.community_utils import logger


@dataclass
class CommunityAction:
    """Represents a logged community action."""

    user_id: str
    action_type: str  # 'join', 'leave', 'create', 'post'
    community_id: str
    timestamp: float = field(default_factory=time.time)


class CommunityHistory:
    """Tracks historical user actions across communities."""

    def __init__(self, max_history_size: int = 5000):
        self.max_history_size = max_history_size
        self._actions: List[CommunityAction] = []

    def record_action(self, user_id: str, action_type: str, community_id: str) -> None:
        action = CommunityAction(user_id=str(user_id), action_type=action_type, community_id=str(community_id))
        self._actions.append(action)
        if len(self._actions) > self.max_history_size:
            self._actions.pop(0)

        logger.info(f"CommunityHistory: Action='{action_type}', user='{user_id}', community='{community_id}'")

    def clear(self) -> None:
        self._actions.clear()
