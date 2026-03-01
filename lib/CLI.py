import argparse
from lib.generate_log import generate_log

# Simple in-memory task list
tasks = []

def add_task(task_name: str):
    """Add a new task as a string."""
    tasks.append(task_name)
    print(f"Task '{task_name}' added!")

def complete_task(index: int):
    """Mark a task as completed by appending ' - Completed'."""
    try:
        tasks[index] += " - Completed"
        print(f"Task #{index} marked as complete!")
    except IndexError:
        print("Error: Task index out of range.")

def show_tasks():
    """Display all tasks."""
    if not tasks:
        print("No tasks found.")
    else:
        for i, task in enumerate(tasks):
            print(f"{i}: {task}")

def main():
    parser = argparse.ArgumentParser(description="Task Management CLI Tool")
    parser.add_argument("--add-task", type=str, help="Add a new task")
    parser.add_argument("--complete-task", type=int, help="Complete task by index")
    parser.add_argument("--show-tasks", action="store_true", help="Display all tasks")
    parser.add_argument("--log-tasks", action="store_true", help="Write tasks to log file")
    args = parser.parse_args()

    if args.add_task:
        add_task(args.add_task)

    if args.complete_task is not None:
        complete_task(args.complete_task)

    if args.show_tasks:
        show_tasks()

    if args.log_tasks:
        if tasks:
            generate_log(tasks)
        else:
            print("No tasks to log.")

if __name__ == "__main__":
    main()