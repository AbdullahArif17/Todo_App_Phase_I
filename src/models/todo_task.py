"""
TodoTask Model

This module defines the TodoTask model with properties, validation, and methods.
"""
from typing import Dict, Any


class TodoTask:
    """
    Represents a single todo task with properties including unique identifier,
    title, optional description, and completion status.
    """

    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a new TodoTask.

        Args:
            id: Unique identifier for the task
            title: Task title (required, not empty)
            description: Task description (optional, defaults to "")
            completed: Completion status (optional, defaults to False)

        Raises:
            ValueError: If title is empty or contains only whitespace
        """
        if not isinstance(id, int):
            raise TypeError("ID must be an integer")

        if not isinstance(title, str):
            raise TypeError("Title must be a string")

        if not title.strip():
            raise ValueError("Title cannot be empty or contain only whitespace")

        if len(title) > 255:
            raise ValueError("Title must be 255 characters or less")

        if not isinstance(description, str):
            raise TypeError("Description must be a string")

        if len(description) > 1000:
            raise ValueError("Description must be 1000 characters or less")

        if not isinstance(completed, bool):
            raise TypeError("Completed must be a boolean")

        self._id = id
        self._title = title.strip()
        self._description = description
        self._completed = completed

    @property
    def id(self) -> int:
        """Get the task ID (read-only after initialization)."""
        return self._id

    @property
    def title(self) -> str:
        """Get the task title."""
        return self._title

    @title.setter
    def title(self, new_title: str):
        """
        Set the task title with validation.

        Args:
            new_title: New title for the task

        Raises:
            ValueError: If new title is empty or contains only whitespace
            TypeError: If new title is not a string
        """
        if not isinstance(new_title, str):
            raise TypeError("Title must be a string")

        if not new_title.strip():
            raise ValueError("Title cannot be empty or contain only whitespace")

        if len(new_title) > 255:
            raise ValueError("Title must be 255 characters or less")

        self._title = new_title.strip()

    @property
    def description(self) -> str:
        """Get the task description."""
        return self._description

    @description.setter
    def description(self, new_description: str):
        """
        Set the task description with validation.

        Args:
            new_description: New description for the task

        Raises:
            TypeError: If new description is not a string
            ValueError: If new description is too long
        """
        if not isinstance(new_description, str):
            raise TypeError("Description must be a string")

        if len(new_description) > 1000:
            raise ValueError("Description must be 1000 characters or less")

        self._description = new_description

    @property
    def completed(self) -> bool:
        """Get the completion status."""
        return self._completed

    @completed.setter
    def completed(self, new_status: bool):
        """
        Set the completion status.

        Args:
            new_status: New completion status for the task

        Raises:
            TypeError: If new status is not a boolean
        """
        if not isinstance(new_status, bool):
            raise TypeError("Completed must be a boolean")

        self._completed = new_status

    def mark_complete(self):
        """Sets completed to True."""
        self._completed = True

    def mark_incomplete(self):
        """Sets completed to False."""
        self._completed = False

    def update_title(self, new_title: str):
        """
        Updates title with validation.

        Args:
            new_title: New title for the task

        Raises:
            ValueError: If new title is empty or contains only whitespace
            TypeError: If new title is not a string
        """
        self.title = new_title

    def update_description(self, new_description: str):
        """
        Updates description with validation.

        Args:
            new_description: New description for the task

        Raises:
            TypeError: If new description is not a string
            ValueError: If new description is too long
        """
        self.description = new_description

    def to_dict(self) -> Dict[str, Any]:
        """
        Returns dictionary representation of the task.

        Returns:
            Dictionary representation of the task
        """
        return {
            "id": self._id,
            "title": self._title,
            "description": self._description,
            "completed": self._completed
        }

    def __str__(self) -> str:
        """
        Returns human-readable string representation of the task.

        Returns:
            String representation of the task
        """
        status = "✓" if self._completed else "○"
        desc_part = f"\n    {self._description}" if self._description else ""
        return f"[{status}] {self._id}. {self._title}{desc_part}"

    def __repr__(self) -> str:
        """Returns detailed string representation of the task."""
        return f"TodoTask(id={self._id}, title='{self._title}', description='{self._description}', completed={self._completed})"