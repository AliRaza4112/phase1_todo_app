"""
Input validation utilities for the todo application.
"""


def validate_task_title(title: str) -> bool:
    """
    Validate a task title.

    Args:
        title (str): The title to validate

    Returns:
        bool: True if the title is valid, False otherwise
    """
    if not title or not title.strip():
        return False
    if len(title.strip()) > 200:  # Reasonable length limit
        return False
    return True


def validate_task_id(task_id: str) -> int:
    """
    Validate and convert a task ID string to integer.

    Args:
        task_id (str): The task ID string to validate

    Returns:
        int: The validated task ID as an integer

    Raises:
        ValueError: If the task ID is not a valid positive integer
    """
    try:
        task_id_int = int(task_id)
        if task_id_int <= 0:
            raise ValueError("Task ID must be a positive integer")
        return task_id_int
    except ValueError:
        raise ValueError(f"'{task_id}' is not a valid task ID. Task ID must be a positive integer.")


def validate_task_status(status: str) -> bool:
    """
    Validate a task status string and convert to boolean.

    Args:
        status (str): The status string to validate ('true', 'false', '1', '0', etc.)

    Returns:
        bool: The validated status as a boolean

    Raises:
        ValueError: If the status is not a valid boolean representation
    """
    status_lower = status.lower().strip()
    if status_lower in ['true', '1', 'yes', 'y', 'on', 'completed', 'done']:
        return True
    elif status_lower in ['false', '0', 'no', 'n', 'off', 'pending', 'not done']:
        return False
    else:
        raise ValueError(f"'{status}' is not a valid status. Use 'true'/'false', '1'/'0', or 'yes'/'no'.")


def sanitize_input(input_str: str) -> str:
    """
    Sanitize user input by stripping leading/trailing whitespace.

    Args:
        input_str (str): The input string to sanitize

    Returns:
        str: The sanitized input string
    """
    if input_str is None:
        return ""
    return input_str.strip()


def validate_non_empty_string(value: str, field_name: str = "Value") -> str:
    """
    Validate that a string is not empty after stripping whitespace.

    Args:
        value (str): The string to validate
        field_name (str): The name of the field for error messages

    Returns:
        str: The validated string after stripping

    Raises:
        ValueError: If the string is empty after stripping
    """
    stripped_value = value.strip() if value else ""
    if not stripped_value:
        raise ValueError(f"{field_name} cannot be empty")
    return stripped_value