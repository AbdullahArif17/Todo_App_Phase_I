# Data Model: Todo Application

**Feature**: Todo Application
**Date**: 2026-01-19
**Status**: Complete

## Overview

This document defines the data models for the Python-based, in-memory console Todo application. It captures the entities identified in the feature specification and defines their properties, relationships, and validation rules.

## Primary Entity: TodoTask

### Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| id | int | Yes | Unique identifier assigned automatically when task is created |
| title | str | Yes | Task title, must not be empty |
| description | str | No | Optional task description, defaults to empty string |
| completed | bool | Yes | Completion status, defaults to False |

### Validation Rules

1. **Title Validation**:
   - Must not be empty or contain only whitespace
   - Must be a string
   - Length should be between 1-255 characters

2. **Description Validation**:
   - Optional field
   - If provided, must be a string
   - Length should be between 0-1000 characters

3. **ID Validation**:
   - Must be unique within the task collection
   - Auto-generated as incrementing integer

4. **Completed Validation**:
   - Must be a boolean value
   - Defaults to False when task is created

### State Transitions

- **Initial State**: When created, `completed` is set to `False`
- **Complete Transition**: `completed` changes from `False` to `True`
- **Incomplete Transition**: `completed` changes from `True` to `False`

### Methods

- `__init__(self, id: int, title: str, description: str = "", completed: bool = False)`: Constructor with validation
- `mark_complete(self)`: Sets completed to True
- `mark_incomplete(self)`: Sets completed to False
- `update_title(self, new_title: str)`: Updates title with validation
- `update_description(self, new_description: str)`: Updates description with validation
- `to_dict(self) -> dict`: Returns dictionary representation
- `__str__(self)`: Returns human-readable string representation

## Supporting Entity: TaskList

### Properties

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| tasks | Dict[int, TodoTask] | Yes | Dictionary mapping task IDs to TodoTask objects |
| next_id | int | Yes | Counter for assigning next available ID |

### Operations

1. **Add Task**: Adds a new TodoTask to the collection with a unique ID
2. **Get Task**: Retrieves a task by its ID
3. **Update Task**: Modifies an existing task
4. **Delete Task**: Removes a task by its ID
5. **List All Tasks**: Returns all tasks in the collection
6. **Filter Tasks**: Returns tasks matching specific criteria (completed/incomplete)

### Validation Rules

1. **ID Uniqueness**: Each task must have a unique ID within the collection
2. **Task Existence**: Operations that reference a task ID must verify the task exists
3. **Data Integrity**: All operations must maintain the integrity of the task data

## Relationships

- The TaskList acts as a container for TodoTask objects
- Each TodoTask has exactly one TaskList owner
- TaskList maintains the relationship through the ID mapping

## Constraints

1. **Memory Limit**: The in-memory collection is limited by available system memory
2. **Single Session**: Data persists only for the duration of the application session
3. **Thread Safety**: The implementation assumes single-threaded access (not thread-safe)

## Serialization

Tasks can be represented in dictionary form for internal operations:
```python
{
    "id": 1,
    "title": "Sample task",
    "description": "Sample description",
    "completed": False
}
```