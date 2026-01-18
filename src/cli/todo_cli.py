"""
TodoCLI

This module provides the console interface and command parsing for the todo application.
"""
import sys
import argparse
from typing import List
from src.services.todo_service import TodoService


class TodoCLI:
    """
    Console interface for the todo application with command parsing.
    """

    def __init__(self):
        """Initialize the CLI with a TodoService."""
        self.service = TodoService()
        self.running = True

    def run(self):
        """Run the main application loop."""

        while self.running:
            try:
                user_input = input("\ntodo> ").strip()
                if not user_input:
                    continue

                self.process_command(user_input)
            except EOFError:
                print("\nGoodbye!")
                break

    def process_command(self, command_line: str):
        """
        Process a command line input.

        Args:
            command_line: The raw command line input from user
        """
        parts = command_line.split(maxsplit=1)
        command = parts[0].lower()
        args = parts[1] if len(parts) > 1 else ""

        if command == "quit" or command == "exit":
            self.handle_quit()
        elif command == "help":
            self.handle_help()
        elif command == "add":
            self.handle_add(args)
        elif command == "view":
            self.handle_view()
        elif command == "complete":
            self.handle_complete(args)
        elif command == "incomplete":
            self.handle_incomplete(args)
        elif command == "update":
            self.handle_update(args)
        elif command == "delete":
            self.handle_delete(args)
        else:
            print(f"Error: Unknown command '{command}'. Type 'help' for available commands.")

    def handle_quit(self):
        """Handle the quit command."""
        self.running = False
        print("Goodbye!")

    def handle_help(self):
        """Handle the help command."""
        print("\nAvailable commands:")
        print("  add \"title\" [\"description\"]    - Add a new task")
        print("  view                           - View all tasks")
        print("  complete <id>                  - Mark task as complete")
        print("  incomplete <id>                - Mark task as incomplete")
        print("  update <id> \"title\" [\"description\"] - Update a task")
        print("  delete <id>                    - Delete a task")
        print("  help                           - Show this help message")
        print("  quit/exit                      - Exit the application")

    def handle_add(self, args: str):
        """
        Handle the add command.

        Args:
            args: Arguments for the add command (title and optional description)
        """
        try:
            parsed_args = self.parse_arguments(args)
            if not parsed_args:
                print("Error: Please provide a title for the task.")
                return

            title = parsed_args[0]
            description = parsed_args[1] if len(parsed_args) > 1 else ""

            task_id = self.service.add_task(title, description)
            print(f"Task added successfully with ID: {task_id}")
        except ValueError as e:
            print(f"Error: {e}")
        except IndexError:
            print("Error: Please provide a title for the task.")

    def handle_view(self):
        """Handle the view command."""
        tasks = self.service.get_all_tasks()

        if not tasks:
            print("\nNo tasks found.")
            return

        print("\nYour Tasks:")
        print("-" * 60)
        for task in tasks:
            print(f"{task}")
        print("-" * 60)

    def handle_complete(self, args: str):
        """
        Handle the complete command.

        Args:
            args: Arguments for the complete command (task ID)
        """
        try:
            task_id = int(args.strip())
            if self.service.mark_task_complete(task_id):
                print(f"Task {task_id} marked as complete.")
            else:
                print(f"Failed to mark task {task_id} as complete.")
        except ValueError:
            print("Error: Please provide a valid task ID (integer).")
        except KeyError:
            print(f"Error: Task with ID {args.strip()} does not exist.")

    def handle_incomplete(self, args: str):
        """
        Handle the incomplete command.

        Args:
            args: Arguments for the incomplete command (task ID)
        """
        try:
            task_id = int(args.strip())
            if self.service.mark_task_incomplete(task_id):
                print(f"Task {task_id} marked as incomplete.")
            else:
                print(f"Failed to mark task {task_id} as incomplete.")
        except ValueError:
            print("Error: Please provide a valid task ID (integer).")
        except KeyError:
            print(f"Error: Task with ID {args.strip()} does not exist.")

    def handle_update(self, args: str):
        """
        Handle the update command.

        Args:
            args: Arguments for the update command (task ID, title, and optional description)
        """
        try:
            parts = self.parse_arguments(args)
            if len(parts) < 2:
                print("Error: Please provide task ID and new title.")
                return

            task_id = int(parts[0])
            title = parts[1]
            description = parts[2] if len(parts) > 2 else None

            # Update task
            success = self.service.update_task(task_id, title, description)
            if success:
                print(f"Task {task_id} updated successfully.")
            else:
                print(f"Failed to update task {task_id}.")
        except ValueError as e:
            if "invalid literal" in str(e):
                print("Error: Please provide a valid task ID (integer).")
            else:
                print(f"Error: {e}")
        except KeyError:
            print(f"Error: Task with ID {parts[0]} does not exist.")

    def handle_delete(self, args: str):
        """
        Handle the delete command.

        Args:
            args: Arguments for the delete command (task ID)
        """
        try:
            task_id = int(args.strip())
            if self.service.delete_task(task_id):
                print(f"Task {task_id} deleted successfully.")
            else:
                print(f"Failed to delete task {task_id}.")
        except ValueError:
            print("Error: Please provide a valid task ID (integer).")
        except KeyError:
            print(f"Error: Task with ID {args.strip()} does not exist.")

    def parse_arguments(self, args_str: str) -> List[str]:
        """
        Parse arguments that may contain quoted strings.

        Args:
            args_str: String containing arguments

        Returns:
            List of parsed arguments
        """
        args = []
        current_arg = ""
        in_quotes = False
        quote_char = None

        i = 0
        while i < len(args_str):
            char = args_str[i]

            if not in_quotes and (char == '"' or char == "'"):
                in_quotes = True
                quote_char = char
            elif in_quotes and char == quote_char:
                in_quotes = False
                quote_char = None
            elif not in_quotes and char == ' ':
                if current_arg:
                    args.append(current_arg)
                    current_arg = ""
            else:
                current_arg += char

            i += 1

        # Add the last argument if it exists
        if current_arg:
            args.append(current_arg)

        return args