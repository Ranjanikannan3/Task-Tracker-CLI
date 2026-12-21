import json
import sys
from datetime import datetime
from pathlib import Path

TASKS_FILE = Path(__file__).with_name("tasks.json")
VALID_STATUSES = {"todo", "in-progress", "done"}


def load_tasks():
    """Load tasks from JSON, creating an empty file when needed."""
    if not TASKS_FILE.exists():
        save_tasks([])
        return []

    try:
        with TASKS_FILE.open("r", encoding="utf-8") as file:
            tasks = json.load(file)
        if not isinstance(tasks, list):
            raise ValueError("The tasks file must contain a JSON list.")
        return tasks
    except (json.JSONDecodeError, OSError, ValueError) as error:
        print(f"Error reading tasks.json: {error}", file=sys.stderr)
        return []


def save_tasks(tasks):
    """Save tasks to the JSON file."""
    try:
        with TASKS_FILE.open("w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)
    except OSError as error:
        print(f"Error saving tasks: {error}", file=sys.stderr)


def add_task(description):
    tasks = load_tasks()
    task_id = max((task["id"] for task in tasks), default=0) + 1
    now = datetime.now().isoformat(timespec="seconds")

    tasks.append({
        "id": task_id,
        "description": description,
        "status": "todo",
        "createdAt": now,
        "updatedAt": now
    })
    save_tasks(tasks)
    print(f"Task added successfully (ID: {task_id})")


def update_task(task_id, description):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["description"] = description
            task["updatedAt"] = datetime.now().isoformat(timespec="seconds")
            save_tasks(tasks)
            print("Task updated successfully.")
            return
    print("Task not found.")


def delete_task(task_id):
    tasks = load_tasks()
    remaining = [task for task in tasks if task["id"] != task_id]
    if len(remaining) == len(tasks):
        print("Task not found.")
        return
    save_tasks(remaining)
    print("Task deleted successfully.")


def mark_task(task_id, status):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = status
            task["updatedAt"] = datetime.now().isoformat(timespec="seconds")
            save_tasks(tasks)
            print(f"Task marked as {status}.")
            return
    print("Task not found.")


def list_tasks(status=None):
    tasks = load_tasks()
    if status is not None:
        tasks = [task for task in tasks if task["status"] == status]

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        print(
            f'ID: {task["id"]} | {task["description"]} | '
            f'Status: {task["status"]}'
        )


def print_usage():
    print("""Task Tracker CLI

Usage:
  python task_cli.py add "Task description"
  python task_cli.py update <id> "New description"
  python task_cli.py delete <id>
  python task_cli.py mark-in-progress <id>
  python task_cli.py mark-done <id>
  python task_cli.py list
  python task_cli.py list done
  python task_cli.py list todo
  python task_cli.py list in-progress
""")


def main():
    args = sys.argv[1:]
    if not args:
        print_usage()
        return

    command = args[0]

    try:
        if command == "add" and len(args) == 2 and args[1].strip():
            add_task(args[1].strip())
        elif command == "update" and len(args) == 3 and args[2].strip():
            update_task(int(args[1]), args[2].strip())
        elif command == "delete" and len(args) == 2:
            delete_task(int(args[1]))
        elif command == "mark-in-progress" and len(args) == 2:
            mark_task(int(args[1]), "in-progress")
        elif command == "mark-done" and len(args) == 2:
            mark_task(int(args[1]), "done")
        elif command == "list" and len(args) <= 2:
            status = args[1] if len(args) == 2 else None
            if status not in (None, *VALID_STATUSES):
                print("Invalid status. Use: done, todo, or in-progress.")
            else:
                list_tasks(status)
        else:
            print_usage()
    except ValueError:
        print("Task ID must be a valid number.")


if __name__ == "__main__":
    main()
