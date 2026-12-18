"""
Program 1: CLI Task Manager
A menu-based application to add, view, search, update, delete,
filter and count daily tasks.
"""

# Tuples hold the fixed options (they should never change)
CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")

# Global state: the task list and the next unique ID
tasks = []
next_id = 1


def get_non_empty_input(prompt):
    """Keep asking until the user types something that is not blank."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Error: This field cannot be empty. Please try again.")


def choose_from_options(title, options):
    """Show a numbered list of options and return the chosen one."""
    while True:
        print(title)
        for number, option in enumerate(options, start=1):
            print(f"  {number}. {option}")
        choice = input("Enter your choice: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        print(f"Error: Invalid choice. Enter a number between 1 and {len(options)}.")


def read_task_id(prompt):
    """Read a task ID and return it as an int, or None if invalid."""
    text = input(prompt).strip()
    if not text.isdigit():
        print("Error: Task ID must be a positive number.")
        return None
    return int(text)


def find_task_by_id(task_id):
    """Return the task with the given ID, or None if not found."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def print_task(task):
    """Print the details of a single task."""
    print(f"ID: {task['id']} | Title: {task['title']} | "
          f"Description: {task['description']} | "
          f"Category: {task['category']} | Status: {task['status']}")


def add_task():
    """Create a new task with a unique ID and 'Pending' status."""
    global next_id
    print("\n--- Add a New Task ---")
    title = get_non_empty_input("Enter task title: ").title()
    description = get_non_empty_input("Enter task description: ")
    category = choose_from_options("Select a category:", CATEGORIES)

    task = {
        "id": next_id,
        "title": title,
        "description": description,
        "category": category,
        "status": STATUSES[0],  # Pending
    }
    tasks.append(task)
    next_id += 1
    print(f"Task added successfully with ID {task['id']}.")


def display_all_tasks():
    """Show every task, or a message if there are none."""
    print("\n--- All Tasks ---")
    if len(tasks) == 0:
        print("No tasks available.")
        return
    for task in tasks:
        print_task(task)


def search_task():
    """Search by task ID (digits) or by title (full or partial text)."""
    print("\n--- Search for a Task ---")
    query = input("Enter task ID or title: ").strip()
    if not query:
        print("Error: Search text cannot be empty.")
        return

    matches = []
    if query.isdigit():
        task = find_task_by_id(int(query))
        if task is not None:
            matches.append(task)
    # Also search titles so numeric titles (e.g. "2024 Plan") still work
    for task in tasks:
        if query.lower() in task["title"].lower() and task not in matches:
            matches.append(task)

    if len(matches) == 0:
        print("Task not found.")
    else:
        print(f"Found {len(matches)} matching task(s):")
        for task in matches:
            print_task(task)


def update_task_status():
    """Change a task's status to Pending or Completed."""
    print("\n--- Update Task Status ---")
    task_id = read_task_id("Enter task ID: ")
    if task_id is None:
        return
    task = find_task_by_id(task_id)
    if task is None:
        print(f"Error: No task found with ID {task_id}.")
        return
    new_status = choose_from_options("Select new status:", STATUSES)
    task["status"] = new_status
    print(f"Task {task_id} status updated to {new_status}.")


def delete_task():
    """Delete a task by ID."""
    print("\n--- Delete a Task ---")
    task_id = read_task_id("Enter task ID: ")
    if task_id is None:
        return
    task = find_task_by_id(task_id)
    if task is None:
        print(f"Error: No task found with ID {task_id}.")
        return
    tasks.remove(task)
    print(f"Task {task_id} ('{task['title']}') deleted successfully.")


def display_tasks_by_category():
    """Show only the tasks that belong to a chosen category."""
    print("\n--- Tasks by Category ---")
    category = choose_from_options("Select a category:", CATEGORIES)
    filtered = [task for task in tasks if task["category"] == category]
    if len(filtered) == 0:
        print(f"No tasks found in the {category} category.")
        return
    for task in filtered:
        print_task(task)


def count_tasks():
    """Display total, pending and completed task counts."""
    pending = 0
    completed = 0
    for task in tasks:
        if task["status"] == "Pending":
            pending += 1
        else:
            completed += 1
    print("\n--- Task Count ---")
    print(f"Total tasks    : {len(tasks)}")
    print(f"Pending tasks  : {pending}")
    print(f"Completed tasks: {completed}")


def show_menu():
    """Print the main menu."""
    print("\n===== CLI TASK MANAGER =====")
    print("1. Add a new task")
    print("2. Display all tasks")
    print("3. Search for a task")
    print("4. Update task status")
    print("5. Delete a task")
    print("6. Display tasks by category")
    print("7. Count tasks")
    print("8. Exit")


def main():
    """Run the menu loop until the user chooses Exit."""
    while True:
        show_menu()
        choice = input("Enter your choice (1-8): ").strip()
        if choice == "1":
            add_task()
        elif choice == "2":
            display_all_tasks()
        elif choice == "3":
            search_task()
        elif choice == "4":
            update_task_status()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            display_tasks_by_category()
        elif choice == "7":
            count_tasks()
        elif choice == "8":
            print("Thank you for using CLI Task Manager. Goodbye!")
            break
        else:
            print("Error: Invalid menu choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
