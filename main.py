from notification_app.factory import NotificationFactory


def demonstrate_notification(
    notification_type: str,
    recipient: str,
    message: str,
) -> None:
    """Create and demonstrate one notification."""

    notification = NotificationFactory.create_notification(
        notification_type
    )
    result = notification.send(recipient, message)
    print(result)


def main() -> None:
    print("Notification Factory Demonstration")
    print("=" * 40)

    demonstrate_notification(
        "email",
        "student@example.com",
        "Your laboratory report has been received.",
    )

    demonstrate_notification(
        "sms",
        "09123456789",
        "Your laboratory schedule is at 1:00 PM.",
    )

    demonstrate_notification(
        "push",
        "Braeden",
        "You have a new assignment notification.",
    )


if __name__ == "__main__":
    main()