"""
TaskManager handles all data operations for tasks.
"""
from typing import Dict, List, Optional
from datetime import datetime
import sys
import os

# Add the parent directory to the path so imports work correctly
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.task import Task


class TaskManager:
    """
    Handles all data operations for tasks (CRUD operations).
    Uses in-memory storage with a dictionary for tasks with ID as key.
    """

    def __init__(self):
        """
        Initialize the TaskManager with an empty dictionary for tasks
        and a counter for generating unique IDs.
        """
        self.tasks: Dict[int, Task] = {}
        self.next_id = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Create and add a new task to the collection.

        Args:
            title (str): Title of the task (required)
            description (str): Description of the task (optional)

        Returns:
            Task: The created Task object
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        task_id = self.next_id
        self.next_id += 1

        task = Task(task_id, title.strip(), description.strip())
        self.tasks[task_id] = task

        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a specific task by its ID.

        Args:
            task_id (int): ID of the task to retrieve

        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        return self.tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks.

        Returns:
            List[Task]: List of all tasks
        """
        return list(self.tasks.values())

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        """
        Update an existing task's details.

        Args:
            task_id (int): ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task

        Returns:
            bool: True if the task was updated, False if the task was not found
        """
        task = self.get_task(task_id)
        if task is None:
            return False

        # Update task details if provided
        if title is not None:
            title = title.strip()
            if not title:
                raise ValueError("Task title cannot be empty")
            task.update_details(title=title)

        if description is not None:
            task.update_details(description=description.strip())

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Remove a task by its ID.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if the task was not found
        """
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False

    def toggle_task_status(self, task_id: int, completed: bool = None) -> bool:
        """
        Toggle the completion status of a task.

        Args:
            task_id (int): ID of the task to update
            completed (bool, optional): Set specific status; if None, toggles current status

        Returns:
            bool: True if the task status was updated, False if the task was not found
        """
        task = self.get_task(task_id)
        if task is None:
            return False

        if completed is None:
            # Toggle the current status
            if task.status:
                task.mark_pending()
            else:
                task.mark_completed()
        else:
            # Set to specific status
            if completed:
                task.mark_completed()
            else:
                task.mark_pending()

        return True

    def search_tasks(self, keyword: str) -> List[Task]:
        """
        Find tasks by keyword in title or description.

        Args:
            keyword (str): Keyword to search for

        Returns:
            List[Task]: List of tasks that match the keyword
        """
        if not keyword:
            return []

        keyword_lower = keyword.lower().strip()
        matching_tasks = []

        for task in self.tasks.values():
            if (keyword_lower in task.title.lower() or
                keyword_lower in task.description.lower()):
                matching_tasks.append(task)

        return matching_tasks

    def filter_tasks(self, status: Optional[bool] = None) -> List[Task]:
        """
        Filter tasks by completion status.

        Args:
            status (Optional[bool]): Filter by status (True for completed,
                                   False for pending, None for all)

        Returns:
            List[Task]: List of tasks matching the status filter
        """
        if status is None:
            # Return all tasks if no status filter is specified
            return self.get_all_tasks()

        filtered_tasks = []
        for task in self.tasks.values():
            if task.status == status:
                filtered_tasks.append(task)

        return filtered_tasks

    def get_next_id(self) -> int:
        """
        Get the next available task ID without incrementing.

        Returns:
            int: The next available task ID
        """
        return self.next_id