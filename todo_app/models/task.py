"""
Task model representing a single todo item.
"""
from datetime import datetime
from typing import Dict, Any


class Task:
    """
    Represents a single todo task with properties and methods.
    """

    def __init__(self, task_id: int, title: str, description: str = "", status: bool = False):
        """
        Initialize a Task instance.

        Args:
            task_id (int): Unique identifier for the task
            title (str): Title of the task (required)
            description (str): Description of the task (optional)
            status (bool): Completion status of the task (default: False for pending)
        """
        self.id = task_id
        self.title = title
        self.description = description
        self.status = status  # False = pending, True = completed
        self.created_at = datetime.now()

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the Task object to a dictionary representation.

        Returns:
            Dict[str, Any]: Dictionary representation of the task
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'status': self.status,
            'created_at': self.created_at.isoformat()
        }

    def __str__(self) -> str:
        """
        String representation of the Task object.

        Returns:
            str: Formatted string representation of the task
        """
        status_str = "Completed" if self.status else "Pending"
        return f"ID: {self.id} | Status: {status_str} | Title: {self.title}"

    def update_details(self, title: str = None, description: str = None) -> None:
        """
        Update the task details.

        Args:
            title (str, optional): New title for the task
            description (str, optional): New description for the task
        """
        if title is not None:
            self.title = title
        if description is not None:
            self.description = description

    def mark_completed(self) -> None:
        """
        Mark the task as completed.
        """
        self.status = True

    def mark_pending(self) -> None:
        """
        Mark the task as pending.
        """
        self.status = False