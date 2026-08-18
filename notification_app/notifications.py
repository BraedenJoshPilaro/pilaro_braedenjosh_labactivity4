from abc import ABC, abstractmethod


class Notification(ABC):
    """Abstract base class for all notification types."""

    @abstractmethod
    def send(self, recipient: str, message: str) -> str:
        """Send a notification and return its confirmation message."""
        pass


class EmailNotification(Notification):
    """Notification sent through email."""

    def send(self, recipient: str, message: str) -> str:
        return f"Email sent to {recipient}: {message}"


class SMSNotification(Notification):
    """Notification sent through SMS."""

    def send(self, recipient: str, message: str) -> str:
        return f"SMS sent to {recipient}: {message}"


class PushNotification(Notification):
    """Notification sent through a push service."""

    def send(self, recipient: str, message: str) -> str:
        return f"Push notification sent to {recipient}: {message}"
