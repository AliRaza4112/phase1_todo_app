#!/usr/bin/env python3
"""
Main entry point for the Todo Application Phase I.
This is a console-based task management system implemented in Python
that operates entirely in memory.
"""
import sys
import os
from typing import NoReturn

# Add the current directory to the path so imports work correctly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from managers.task_manager import TaskManager
from ui.user_interface import UserInterface


def main() -> NoReturn:
    """
    Main application loop for the Todo Application.
    """
    print("Welcome to the Todo Application!")
    print("This is a console-based task management system running in memory.")

    # Initialize the application components
    task_manager = TaskManager()
    user_interface = UserInterface(task_manager)

    while True:
        try:
            # Display the menu
            user_interface.display_menu()

            # Get user choice
            choice = user_interface.get_user_choice()

            # Handle user choice
            if choice == 1:
                user_interface.handle_view_tasks()
            elif choice == 2:
                user_interface.handle_create_task()
            elif choice == 3:
                user_interface.handle_update_task()
            elif choice == 4:
                user_interface.handle_delete_task()
            elif choice == 5:
                user_interface.handle_toggle_task_status()
            elif choice == 6:
                user_interface.handle_search_tasks()
            elif choice == 7:
                user_interface.handle_filter_tasks()
            elif choice == 8:
                print("\nThank you for using the Todo Application!")
                print("Goodbye!")
                sys.exit(0)
            else:
                print("Invalid choice. Please enter a number between 1 and 8.")

        except KeyboardInterrupt:
            print("\n\nApplication interrupted by user.")
            print("Exiting...")
            sys.exit(0)
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}")
            print("Please try again or contact support if the issue persists.")


if __name__ == "__main__":
    main()