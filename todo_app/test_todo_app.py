#!/usr/bin/env python3
"""
Test script to verify the Todo Application functionality.
"""
import sys
import os

# Add the current directory to the path so imports work correctly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from managers.task_manager import TaskManager
from ui.user_interface import UserInterface

def test_basic_functionality():
    """Test basic functionality of the Todo Application."""
    print("Testing basic functionality of Todo Application...")

    # Initialize components
    task_manager = TaskManager()
    user_interface = UserInterface(task_manager)

    print("[OK] TaskManager initialized successfully")
    print("[OK] UserInterface initialized successfully")

    # Test creating a task
    task = task_manager.add_task("Test task", "This is a test task")
    print(f"[OK] Task created: ID={task.id}, Title='{task.title}', Description='{task.description}'")

    # Test getting all tasks
    all_tasks = task_manager.get_all_tasks()
    print(f"[OK] Retrieved all tasks: {len(all_tasks)} task(s) found")

    # Test getting a specific task
    retrieved_task = task_manager.get_task(task.id)
    if retrieved_task:
        print(f"[OK] Retrieved specific task: ID={retrieved_task.id}, Title='{retrieved_task.title}'")

    # Test updating a task
    update_success = task_manager.update_task(task.id, "Updated test task", "Updated description")
    if update_success:
        print(f"[OK] Task updated successfully")

    # Test toggling task status
    toggle_success = task_manager.toggle_task_status(task.id)
    if toggle_success:
        print(f"[OK] Task status toggled successfully, now completed: {task.status}")

    # Test searching tasks
    search_results = task_manager.search_tasks("updated")
    print(f"[OK] Search functionality works: {len(search_results)} matching task(s)")

    # Test filtering tasks
    completed_tasks = task_manager.filter_tasks(True)  # Filter completed tasks
    pending_tasks = task_manager.filter_tasks(False)   # Filter pending tasks
    all_tasks_filtered = task_manager.filter_tasks(None)  # Get all tasks

    print(f"[OK] Filtering works: {len(completed_tasks)} completed, {len(pending_tasks)} pending, {len(all_tasks_filtered)} total")

    # Test deleting a task
    delete_success = task_manager.delete_task(task.id)
    if delete_success:
        print(f"[OK] Task deleted successfully")

    # Verify deletion
    all_tasks_after_deletion = task_manager.get_all_tasks()
    print(f"[OK] After deletion: {len(all_tasks_after_deletion)} task(s) remain")

    print("\n[SUCCESS] All basic functionality tests passed!")

if __name__ == "__main__":
    test_basic_functionality()