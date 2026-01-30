"""
UserInterface manages console interaction and menu navigation.
"""
from typing import Optional
import sys
import os

# Add the parent directory to the path so imports work correctly
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from managers.task_manager import TaskManager
from utils.validators import validate_task_title, validate_task_id, sanitize_input


class UserInterface:
    """
    Manages console interaction and menu navigation for the todo application.
    """

    def __init__(self, task_manager: TaskManager):
        """
        Initialize the UserInterface with a TaskManager instance.

        Args:
            task_manager (TaskManager): Instance of TaskManager to interact with
        """
        self.task_manager = task_manager

    def display_menu(self) -> None:
        """
        Display the main menu with numbered options.
        """
        print("\n" + "="*40)
        print("Todo Application - Main Menu")
        print("="*40)
        print("1. View All Tasks")
        print("2. Add New Task")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task as Completed")
        print("6. Search Tasks")
        print("7. Filter Tasks")
        print("8. Exit")
        print("="*40)

    def get_user_choice(self) -> int:
        """
        Get and validate user's menu choice.

        Returns:
            int: The user's menu choice (1-8)
        """
        while True:
            try:
                choice = int(input("Choose an option (1-8): "))
                if 1 <= choice <= 8:
                    return choice
                else:
                    print("Invalid choice. Please enter a number between 1 and 8.")
            except ValueError:
                print("Invalid input. Please enter a number between 1 and 8.")

    def handle_create_task(self) -> None:
        """
        Handle the creation of a new task.
        """
        print("\n--- Add New Task ---")
        title_input = input("Enter task title: ")
        title = sanitize_input(title_input)

        if not validate_task_title(title):
            print("Task title cannot be empty or exceed 200 characters!")
            return

        description_input = input("Enter task description (optional, press Enter to skip): ")
        description = sanitize_input(description_input)

        try:
            task = self.task_manager.add_task(title, description)
            print(f"Task '{task.title}' created successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error creating task: {e}")

    def handle_view_tasks(self) -> None:
        """
        Handle viewing all tasks.
        """
        print("\n--- All Tasks ---")
        tasks = self.task_manager.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        for task in tasks:
            print(task)
            print(f"Description: {task.description}")
            print(f"Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            print("-" * 30)

    def handle_update_task(self) -> None:
        """
        Handle updating an existing task.
        """
        print("\n--- Update Task ---")

        if not self.task_manager.get_all_tasks():
            print("No tasks available to update.")
            return

        task_id_input = input("Enter task ID to update: ")
        try:
            task_id = validate_task_id(task_id_input)
        except ValueError as e:
            print(f"Invalid task ID: {e}")
            return

        # Check if task exists
        task = self.task_manager.get_task(task_id)
        if not task:
            print(f"No task found with ID {task_id}.")
            return

        print(f"Current task: {task}")
        print(f"Current description: {task.description}")

        new_title_input = input(f"Enter new title (or press Enter to keep '{task.title}'): ")
        new_description_input = input(f"Enter new description (or press Enter to keep current): ")

        new_title = sanitize_input(new_title_input)
        new_description = sanitize_input(new_description_input)

        # Use None if user pressed Enter to keep current value
        title_to_update = new_title if new_title else None
        description_to_update = new_description if new_description != "" else None

        # If the user entered an empty string for description, treat it as an update to empty
        if new_description == "":
            description_to_update = ""

        # Validate the new title if it's being updated
        if title_to_update is not None and not validate_task_title(title_to_update):
            print("Task title cannot be empty or exceed 200 characters!")
            return

        success = self.task_manager.update_task(task_id, title_to_update, description_to_update)

        if success:
            print(f"Task {task_id} updated successfully.")
        else:
            print(f"Failed to update task {task_id}.")

    def handle_delete_task(self) -> None:
        """
        Handle deleting a task with confirmation.
        """
        print("\n--- Delete Task ---")

        if not self.task_manager.get_all_tasks():
            print("No tasks available to delete.")
            return

        task_id_input = input("Enter task ID to delete: ")
        try:
            task_id = validate_task_id(task_id_input)
        except ValueError as e:
            print(f"Invalid task ID: {e}")
            return

        # Check if task exists
        task = self.task_manager.get_task(task_id)
        if not task:
            print(f"No task found with ID {task_id}.")
            return

        print(f"You are about to delete: {task}")
        confirm = input("Are you sure you want to delete this task? (y/N): ").lower()

        if confirm in ['y', 'yes']:
            success = self.task_manager.delete_task(task_id)
            if success:
                print(f"Task {task_id} deleted successfully.")
            else:
                print(f"Failed to delete task {task_id}.")
        else:
            print("Task deletion cancelled.")

    def handle_toggle_task_status(self) -> None:
        """
        Handle marking a task as completed or pending.
        """
        print("\n--- Toggle Task Status ---")

        if not self.task_manager.get_all_tasks():
            print("No tasks available to update.")
            return

        task_id_input = input("Enter task ID to toggle status: ")
        try:
            task_id = validate_task_id(task_id_input)
        except ValueError as e:
            print(f"Invalid task ID: {e}")
            return

        # Check if task exists
        task = self.task_manager.get_task(task_id)
        if not task:
            print(f"No task found with ID {task_id}.")
            return

        print(f"Current task: {task}")
        new_status = not task.status
        status_text = "completed" if new_status else "pending"

        success = self.task_manager.toggle_task_status(task_id)

        if success:
            print(f"Task {task_id} marked as {status_text}.")
        else:
            print(f"Failed to update task {task_id} status.")

    def handle_search_tasks(self) -> None:
        """
        Handle searching tasks by keyword.
        """
        print("\n--- Search Tasks ---")
        keyword_input = input("Enter keyword to search: ")
        keyword = sanitize_input(keyword_input)

        if not keyword:
            print("Keyword cannot be empty!")
            return

        matching_tasks = self.task_manager.search_tasks(keyword)

        if not matching_tasks:
            print("No tasks found matching the keyword.")
            return

        print(f"Found {len(matching_tasks)} task(s) matching '{keyword}':")
        for task in matching_tasks:
            print(task)
            print(f"Description: {task.description}")
            print("-" * 30)

    def handle_filter_tasks(self) -> None:
        """
        Handle filtering tasks by status.
        """
        print("\n--- Filter Tasks ---")
        print("1. Show completed tasks")
        print("2. Show pending tasks")
        print("3. Show all tasks")

        try:
            choice_input = input("Choose an option (1-3): ")
            choice = int(choice_input)

            if choice == 1:
                status_filter = True
                status_text = "completed"
            elif choice == 2:
                status_filter = False
                status_text = "pending"
            elif choice == 3:
                status_filter = None
                status_text = "all"
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")
                return

        except ValueError:
            print("Invalid input. Please enter a number.")
            return

        filtered_tasks = self.task_manager.filter_tasks(status_filter)

        if not filtered_tasks:
            print(f"No {status_text} tasks found.")
            return

        print(f"Showing {status_text} tasks ({len(filtered_tasks)} total):")
        for task in filtered_tasks:
            print(task)
            print(f"Description: {task.description}")
            print("-" * 30)