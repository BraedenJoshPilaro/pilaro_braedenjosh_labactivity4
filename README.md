# Lab Activity 4: Design Patterns and Unit Testing

## Student

Braeden Josh V. Pilaro

## Course

CPE106L-4 Software Design Laboratory

## Project Description

This project is a Python notification application that demonstrates the
Factory Method design pattern. The factory creates Email, SMS, or Push
notification objects according to a supplied notification type.

## Selected Design Pattern

The project uses the Factory Method pattern.

This pattern fits the problem because the application needs to create
different notification objects that follow the same interface. The main
program does not need to know the specific class construction details.
It only requests a notification object from NotificationFactory.

The pattern also makes the project easier to maintain. A new notification
type can be added by creating a new class and registering it in the
factory.

## Project Structure

- `notification_app/notifications.py`: Notification interface and classes
- `notification_app/factory.py`: Notification factory
- `tests/test_notifications.py`: Automated unit tests
- `main.py`: Sample application
- `screenshots/`: Execution and testing evidence
- `environment.yml`: Conda environment specification

## Requirements

- Anaconda or Miniconda
- Python 3.12

No third-party Python package is required because the tests use the
built-in `unittest` framework.

## Environment Setup

Create the environment: