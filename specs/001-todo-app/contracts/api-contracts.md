# API Contracts: Todo Application

**Feature**: Todo Application
**Date**: 2026-01-19
**Status**: Complete

## Overview

This document defines the API contracts for the internal interfaces of the Python-based, in-memory console Todo application. These contracts represent the agreed-upon interfaces between different layers of the application.

## Service Layer Contracts

### TodoService Interface

#### Methods

**add_task(title: str, description: str = "") -> int**
- **Purpose**: Create a new todo task
- **Parameters**:
  - `title` (str): Task title (required, not empty)
  - `description` (str): Task description (optional)
- **Returns**: int - The ID of the newly created task
- **Exceptions**: ValueError if title is empty
- **Post-condition**: Task exists in the task collection with completed=False

**get_task(task_id: int) -> TodoTask**
- **Purpose**: Retrieve a task by its ID
- **Parameters**:
  - `task_id` (int): Unique identifier of the task
- **Returns**: TodoTask object
- **Exceptions**: KeyError if task_id does not exist
- **Pre-condition**: Task with task_id must exist

**get_all_tasks() -> List[TodoTask]**
- **Purpose**: Retrieve all tasks
- **Parameters**: None
- **Returns**: List of all TodoTask objects
- **Exceptions**: None
- **Post-condition**: Returns complete list of all tasks

**update_task(task_id: int, title: str = None, description: str = None) -> bool**
- **Purpose**: Update an existing task
- **Parameters**:
  - `task_id` (int): Unique identifier of the task
  - `title` (str): New title (optional)
  - `description` (str): New description (optional)
- **Returns**: bool - True if update successful, False otherwise
- **Exceptions**: KeyError if task_id does not exist, ValueError if title is empty
- **Pre-condition**: Task with task_id must exist
- **Post-condition**: Task properties updated as specified

**delete_task(task_id: int) -> bool**
- **Purpose**: Delete a task by its ID
- **Parameters**:
  - `task_id` (int): Unique identifier of the task
- **Returns**: bool - True if deletion successful, False otherwise
- **Exceptions**: KeyError if task_id does not exist
- **Post-condition**: Task no longer exists in collection

**mark_task_complete(task_id: int) -> bool**
- **Purpose**: Mark a task as complete
- **Parameters**:
  - `task_id` (int): Unique identifier of the task
- **Returns**: bool - True if operation successful, False otherwise
- **Exceptions**: KeyError if task_id does not exist
- **Pre-condition**: Task with task_id must exist
- **Post-condition**: Task's completed property is True

**mark_task_incomplete(task_id: int) -> bool**
- **Purpose**: Mark a task as incomplete
- **Parameters**:
  - `task_id` (int): Unique identifier of the task
- **Returns**: bool - True if operation successful, False otherwise
- **Exceptions**: KeyError if task_id does not exist
- **Pre-condition**: Task with task_id must exist
- **Post-condition**: Task's completed property is False

## Model Contracts

### TodoTask Class

#### Properties

- `id: int` - Unique identifier (read-only after initialization)
- `title: str` - Task title (read/write)
- `description: str` - Task description (read/write)
- `completed: bool` - Completion status (read/write)

#### Constructor

**__init__(self, id: int, title: str, description: str = "", completed: bool = False)**
- **Parameters**:
  - `id` (int): Unique identifier for the task
  - `title` (str): Task title (required, not empty)
  - `description` (str): Task description (optional, defaults to "")
  - `completed` (bool): Completion status (optional, defaults to False)
- **Exceptions**: ValueError if title is empty

## CLI Interface Contracts

### CLI Command Processing

The CLI accepts the following commands:

**add** "title" ["description"]
- **Validates**: Title is not empty
- **Calls**: TodoService.add_task()
- **Output**: Confirmation message with new task ID

**view**
- **Calls**: TodoService.get_all_tasks()
- **Output**: Formatted list of all tasks with status indicators

**update** id "title" ["description"]
- **Validates**: ID exists, title is not empty
- **Calls**: TodoService.update_task()
- **Output**: Success or error message

**delete** id
- **Validates**: ID exists
- **Calls**: TodoService.delete_task()
- **Output**: Success or error message

**complete** id
- **Validates**: ID exists
- **Calls**: TodoService.mark_task_complete()
- **Output**: Success or error message

**incomplete** id
- **Validates**: ID exists
- **Calls**: TodoService.mark_task_incomplete()
- **Output**: Success or error message

## Error Handling Contracts

All methods follow these error handling patterns:

- **Validation errors**: Raise ValueError with descriptive message
- **Lookup errors**: Raise KeyError with descriptive message
- **Successful operations**: Return appropriate success indicator
- **Failed operations**: Return appropriate failure indicator with error message