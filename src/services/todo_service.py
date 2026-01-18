"""
TodoService

This module implements the business logic for task operations.
"""
from typing import List, Optional
from src.models.task_list import TaskList
from src.models.todo_task import TodoTask


class TodoService:
    """
    Service layer for business logic related to todo tasks.
    """

    def __init__(self):
        """Initialize the TodoService with a TaskList."""
        self._task_list = TaskList()

    def add_task(self, title: str, description: str = "") -> int:
        """
        Create a new todo task.

        Args:
            title: Task title (required, not empty)
            description: Task description (optional)

        Returns:
            ID of the newly created task

        Raises:
            ValueError: If title is empty
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        return self._task_list.add_task(title, description)

    def get_task(self, task_id: int) -> TodoTask:
        """
        Retrieve a task by its ID.

        Args:
            task_id: Unique identifier of the task

        Returns:
            TodoTask object

        Raises:
            KeyError: If task_id does not exist
        """
        return self._task_list.get_task(task_id)

    def get_all_tasks(self) -> List[TodoTask]:
        """
        Retrieve all tasks.

        Returns:
            List of all TodoTask objects
        """
        return self._task_list.get_all_tasks()

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update an existing task.

        Args:
            task_id: Unique identifier of the task
            title: New title (optional)
            description: New description (optional)

        Returns:
            True if update successful, False otherwise

        Raises:
            KeyError: If task_id does not exist
            ValueError: If title is empty
        """
        # Validate the new title if provided
        if title is not None and (not title or not title.strip()):
            raise ValueError("Task title cannot be empty")

        return self._task_list.update_task(task_id, title, description)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: Unique identifier of the task

        Returns:
            True if deletion successful, False otherwise

        Raises:
            KeyError: If task_id does not exist
        """
        return self._task_list.delete_task(task_id)

    def mark_task_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.

        Args:
            task_id: Unique identifier of the task

        Returns:
            True if operation successful, False otherwise

        Raises:
            KeyError: If task_id does not exist
        """
        return self._task_list.mark_task_complete(task_id)

    def mark_task_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.

        Args:
            task_id: Unique identifier of the task

        Returns:
            True if operation successful, False otherwise

        Raises:
            KeyError: If task_id does not exist
        """
        return self._task_list.mark_task_incomplete(task_id)

    @property
    def task_list(self):
        """Get the underlying TaskList (for testing purposes)."""
        return self._task_list