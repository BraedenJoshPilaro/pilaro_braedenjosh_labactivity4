import unittest

from notification_app.factory import NotificationFactory
from notification_app.notifications import (
    EmailNotification,
    PushNotification,
    SMSNotification,
)


class TestNotificationFactory(unittest.TestCase):
    """Unit tests for the notification classes and factory."""

    def test_email_notification(self) -> None:
        notification = NotificationFactory.create_notification("email")

        self.assertIsInstance(notification, EmailNotification)
        self.assertEqual(
            notification.send("student@example.com", "Hello"),
            "Email sent to student@example.com: Hello",
        )

    def test_sms_notification(self) -> None:
        notification = NotificationFactory.create_notification("sms")

        self.assertIsInstance(notification, SMSNotification)
        self.assertEqual(
            notification.send("09123456789", "Class starts now"),
            "SMS sent to 09123456789: Class starts now",
        )

    def test_push_notification_is_case_insensitive(self) -> None:
        notification = NotificationFactory.create_notification(" PUSH ")

        self.assertIsInstance(notification, PushNotification)
        self.assertEqual(
            notification.send("Braeden", "New assignment"),
            "Push notification sent to Braeden: New assignment",
        )

    def test_invalid_notification_type(self) -> None:
        with self.assertRaises(ValueError):
            NotificationFactory.create_notification("fax")


if __name__ == "__main__":
    unittest.main()