"""
TaskList Model

This module defines the TaskList model for managing collections of TodoTask objects.
"""
from typing import Dict, List, Optional
from .todo_task import TodoTask


class TaskList:
    """
    Collection of todo tasks maintained in memory during application session.
    """

    def __init__(self):
        """Initialize an empty task list with next_id counter."""
        self._tasks: Dict[int, TodoTask] = {}
        self._next_id: int = 1

    @property
    def tasks(self) -> Dict[int, TodoTask]:
        """Get the dictionary mapping task IDs to TodoTask objects."""
        return self._tasks.copy()  # Return a copy to prevent external modification

    @property
    def next_id(self) -> int:
        """Get the counter for assigning next available ID."""
        return self._next_id

    def _get_next_id(self) -> int:
        """
        Get and increment the next available ID.

        Returns:
            Next available ID for a new task
        """
        current_id = self._next_id
        self._next_id += 1
        return current_id

    def add_task(self, title: str, description: str = "") -> int:
        """
        Add a new TodoTask to the collection with a unique ID.

        Args:
            title: Title of the new task
            description: Description of the new task (optional)

        Returns:
            ID of the newly created task

        Raises:
            ValueError: If title is empty or invalid
        """
        new_id = self._get_next_id()
        task = TodoTask(id=new_id, title=title, description=description, completed=False)
        self._tasks[new_id] = task
        return new_id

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
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")
        return self._tasks[task_id]

    def get_all_tasks(self) -> List[TodoTask]:
        """
        Return all tasks in the collection.

        Returns:
            List of all TodoTask objects
        """
        return list(self._tasks.values())

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Modify an existing task.

        Args:
            task_id: Unique identifier of the task
            title: New title (optional)
            description: New description (optional)

        Returns:
            True if update successful, False otherwise

        Raises:
            KeyError: If task_id does not exist
            ValueError: If new title is empty or invalid
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")

        task = self._tasks[task_id]

        if title is not None:
            task.update_title(title)

        if description is not None:
            task.update_description(description)

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Remove a task by its ID.

        Args:
            task_id: Unique identifier of the task

        Returns:
            True if deletion successful, False otherwise

        Raises:
            KeyError: If task_id does not exist
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")

        del self._tasks[task_id]
        return True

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
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")

        task = self._tasks[task_id]
        task.mark_complete()
        return True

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
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} does not exist")

        task = self._tasks[task_id]
        task.mark_incomplete()
        return True

    def get_completed_tasks(self) -> List[TodoTask]:
        """
        Return tasks that are marked as completed.

        Returns:
            List of completed TodoTask objects
        """
        return [task for task in self._tasks.values() if task.completed]

    def get_pending_tasks(self) -> List[TodoTask]:
        """
        Return tasks that are marked as pending (not completed).

        Returns:
            List of pending TodoTask objects
        """
        return [task for task in self._tasks.values() if not task.completed]