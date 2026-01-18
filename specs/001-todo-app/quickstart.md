# Quickstart Guide: Todo Application

**Feature**: Todo Application
**Date**: 2026-01-19
**Status**: Complete

## Overview

This guide provides instructions for getting started with the Python-based, in-memory console Todo application. The application allows users to manage tasks through a simple command-line interface.

## Prerequisites

- Python 3.13 or higher
- Console/terminal access

## Installation

The application is contained in a single Python file with no external dependencies:

1. Clone or download the repository
2. Navigate to the project directory
3. Ensure Python 3.13+ is installed and accessible

## Running the Application

### Direct Execution
```bash
python -m src
```

### Alternative Execution
```bash
cd src
python __main__.py
```

## Available Commands

### Add a New Task
```
add "Task Title" "Optional Description"
```
- Creates a new task with the given title
- Description is optional
- Task is initially marked as incomplete
- Example: `add "Buy groceries" "Milk, bread, eggs"`

### View All Tasks
```
view
```
- Displays all tasks with their status
- Shows ID, title, description, and completion status
- Completed tasks are marked clearly with ✓, pending with ○
- Example: `view`

### Update a Task
```
update <id> "New Title" "Optional New Description"
```
- Updates an existing task by ID
- Both title and description can be updated
- Example: `update 1 "Updated task title" "New description"`

### Delete a Task
```
delete <id>
```
- Permanently removes a task by ID
- Example: `delete 1`

### Mark Task as Complete
```
complete <id>
```
- Marks a task as completed
- Example: `complete 1`

### Mark Task as Incomplete
```
incomplete <id>
```
- Marks a completed task as incomplete
- Example: `incomplete 1`

### Help
```
help
```
- Displays all available commands and their usage

### Quit
```
quit
```
or
```
exit
```
- Exits the application

## Example Workflow

1. **Start the application**:
   ```bash
   python -m src
   ```

2. **Add some tasks**:
   ```
   add "Complete project proposal" "Draft and submit to manager"
   add "Buy groceries" "Milk, bread, eggs, vegetables"
   add "Schedule meeting" "With team to discuss timeline"
   ```

3. **View all tasks**:
   ```
   view
   ```

4. **Complete a task**:
   ```
   complete 1
   ```

5. **View updated list**:
   ```
   view
   ```

## Error Handling

- Invalid commands will display helpful error messages
- Attempting operations on non-existent tasks will show appropriate warnings
- Empty titles will be rejected when adding or updating tasks
- Invalid task IDs will result in clear error messages

## Architecture Overview

The application follows a clean architecture pattern:

- **Models** (`src/models/todo_task.py`): Handles data representation and validation
- **Services** (`src/services/todo_service.py`): Implements business logic
- **CLI** (`src/cli/todo_cli.py`): Manages user interaction and command parsing
- **Main Entry Point** (`src/__main__.py`): Coordinates application components

## Project Structure

```
src/
├── models/
│   └── todo_task.py     # TodoTask model with properties and validation
├── services/
│   └── todo_service.py  # Business logic for task operations
├── cli/
│   └── todo_cli.py      # Console interface and command parsing
└── __main__.py          # Main application entry point
```

## Testing

Unit and integration tests are located in the `tests/` directory:

```bash
python -m unittest discover tests/
```