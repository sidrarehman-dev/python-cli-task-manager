"""
Program 2: Task Summary and Progress Analyzer
Collects task information from the user and prints a summary report.
This program is fully independent of task_manager.py.
"""

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def get_task_count():
    """Ask how many tasks to analyze; accept only whole numbers >= 0."""
    while True:
        text = input("How many tasks do you want to analyze? ").strip()
        if text.isdigit():
            return int(text)
        print("Error: Please enter a whole number (0 or more).")


def get_title(number):
    """Read a non-empty task title."""
    while True:
        title = input(f"  Task {number} title: ").strip()
        if title:
            return title.title()
        print("  Error: Task title cannot be empty.")


def get_valid_option(prompt, options):
    """Read text and accept it only if it matches one of the options."""
    while True:
        value = input(prompt).strip().title()
        if value in options:
            return value
        print(f"  Error: Invalid input. Choose from: {', '.join(options)}")


def collect_tasks(count):
    """Collect title, category and status for each task."""
    task_list = []
    for number in range(1, count + 1):
        print(f"\nEnter details for task {number}:")
        title = get_title(number)
        category = get_valid_option(
            f"  Category ({'/'.join(CATEGORIES)}): ", CATEGORIES)
        status = get_valid_option(
            f"  Status ({'/'.join(STATUSES)}): ", STATUSES)
        task_list.append({"title": title, "category": category, "status": status})
    return task_list


def calculate_percentage(completed, total):
    """Return completion percentage; 0.0 when there are no tasks."""
    if total == 0:
        return 0.0
    return completed / total * 100


def generate_report(task_list):
    """Print the full summary report."""
    total = len(task_list)
    print("\n========== TASK SUMMARY REPORT ==========")
    if total == 0:
        print("No tasks to analyze.")
        return

    pending_titles = []
    completed_titles = []
    category_counts = {category: 0 for category in CATEGORIES}

    for task in task_list:
        category_counts[task["category"]] += 1
        if task["status"] == "Completed":
            completed_titles.append(task["title"])
        else:
            pending_titles.append(task["title"])

    completed = len(completed_titles)
    pending = len(pending_titles)
    percentage = calculate_percentage(completed, total)

    print(f"Total tasks          : {total}")
    print(f"Completed tasks      : {completed}")
    print(f"Pending tasks        : {pending}")
    print("Tasks per category:")
    for category in CATEGORIES:
        print(f"  {category}: {category_counts[category]}")
    print(f"Completion percentage: {percentage:.2f}%")

    print("\nPending tasks:")
    if pending_titles:
        for title in pending_titles:
            print(f"  - {title}")
    else:
        print("  None")

    print("\nCompleted tasks:")
    if completed_titles:
        for title in completed_titles:
            print(f"  - {title}")
    else:
        print("  None")


def main():
    print("===== TASK SUMMARY AND PROGRESS ANALYZER =====")
    count = get_task_count()
    task_list = collect_tasks(count)
    generate_report(task_list)


if __name__ == "__main__":
    main()
