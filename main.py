#!/usr/bin/env python3
"""
Todo Application - Main Entry Point

This module serves as the entry point for the console-based todo application.
"""
from src.cli.todo_cli import TodoCLI
import sys


def main():
    """Main entry point for the todo application."""
    print("┌─────────────────────────────────────┐")
    print("│         TODO APPLICATION            │")
    print("├─────────────────────────────────────┤")
    print("│ Commands:                           │")
    print("│   add \"title\" \"desc\" - Add task     │")
    print("│   view              - See all tasks │")
    print("│   complete <id>     - Mark done     │")
    print("│   update <id>       - Edit task     │")
    print("│   delete <id>       - Remove task   │")
    print("│   help              - Show all cmds │")
    print("│   quit              - Exit app      │")
    print("└─────────────────────────────────────┘")

    try:
        cli = TodoCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\nGoodbye!")
        sys.exit(0)


if __name__ == "__main__":
    main()
