"""Notification Service managing community alerts and social events."""

import time
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional


@dataclass
class Notification:
    """Represents a user notification event."""

    notification_id: str
    recipient_id: str
    title: str
    message: str
    read: bool = False
    timestamp: float = field(default_factory=time.time)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "notification_id": self.notification_id,
            "recipient_id": self.recipient_id,
            "title": self.title,
            "message": self.message,
            "read": self.read,
            "timestamp": self.timestamp,
        }


class NotificationService:
    """Manages creation, delivery, and tracking of user notifications."""

    def __init__(self):
        self._notifications: Dict[str, List[Notification]] = {}

    def send_notification(self, recipient_id: str, title: str, message: str) -> Notification:
        r_str = str(recipient_id)
        if r_str not in self._notifications:
            self._notifications[r_str] = []

        n_id = f"NOTIF-{int(time.time()*1000)}"
        notif = Notification(
            notification_id=n_id,
            recipient_id=r_str,
            title=title,
            message=message,
        )
        self._notifications[r_str].append(notif)
        return notif

    def get_user_notifications(self, recipient_id: str, unread_only: bool = False) -> List[Notification]:
        r_str = str(recipient_id)
        notifs = self._notifications.get(r_str, [])
        if unread_only:
            return [n for n in notifs if not n.read]
        return notifs

    def mark_as_read(self, recipient_id: str, notification_id: str) -> bool:
        r_str = str(recipient_id)
        notifs = self._notifications.get(r_str, [])
        for n in notifs:
            if n.notification_id == notification_id:
                n.read = True
                return True
        return False
