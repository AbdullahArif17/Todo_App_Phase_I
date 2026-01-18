"""
Todo Application - Main Entry Point

This module serves as the entry point for the console-based todo application.
"""
from src.cli.todo_cli import TodoCLI
import sys


def main():
    """Main entry point for the todo application."""
    try:
        cli = TodoCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\nGoodbye!")
        sys.exit(0)


if __name__ == "__main__":
    main()