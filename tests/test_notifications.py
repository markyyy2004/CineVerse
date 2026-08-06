"""Unit tests for NotificationService."""

import unittest
from src.community.notification_service import NotificationService


class TestNotifications(unittest.TestCase):
    """Test suite covering notification alerts and delivery."""

    def test_send_and_read_notifications(self):
        """Tests sending and reading notifications."""
        service = NotificationService()
        notif = service.send_notification("U1", "New Discussion", "Check out the new poll!")

        unread = service.get_user_notifications("U1", unread_only=True)
        self.assertEqual(len(unread), 1)

        service.mark_as_read("U1", notif.notification_id)
        unread_after = service.get_user_notifications("U1", unread_only=True)
        self.assertEqual(len(unread_after), 0)


if __name__ == "__main__":
    unittest.main()
