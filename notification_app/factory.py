from notification_app.notifications import (
    EmailNotification,
    Notification,
    PushNotification,
    SMSNotification,
)


class NotificationFactory:
    """Factory responsible for creating notification objects."""

    @staticmethod
    def create_notification(notification_type: str) -> Notification:
        if not isinstance(notification_type, str):
            raise TypeError("Notification type must be a string.")

        normalized_type = notification_type.strip().lower()

        notification_classes = {
            "email": EmailNotification,
            "sms": SMSNotification,
            "push": PushNotification,
        }

        notification_class = notification_classes.get(normalized_type)

        if notification_class is None:
            raise ValueError(
                f"Unsupported notification type: {notification_type}"
            )

        return notification_class()