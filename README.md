# Project Studio: CLI Task Manager

A command-line **Task Manager** written in Python. It helps users organise their daily tasks and generate a progress report. The repository contains two independent programs that use only core Python (no external libraries).

## Description of Both Programs

### Program 1: `task_manager.py` (CLI Task Manager)
An interactive, menu-based application. Tasks live in memory while the program runs.

- **Add a task** – title, description, category (Study / Work / Personal / Health). Gets a unique ID and starts as `Pending`. Empty titles/descriptions are rejected.
- **Display all tasks** – shows ID, title, description, category and status, or a message if there are none.
- **Search** – by task ID or by title (case-insensitive, partial match allowed).
- **Update status** – `Pending` or `Completed`, with validation of the ID and the status choice.
- **Delete** – by ID, with a confirmation message and handling of invalid IDs.
- **Display by category** – shows only the tasks of the chosen category.
- **Count tasks** – total, pending and completed.
- **Menu loop** – runs until Exit is chosen; invalid choices never crash the program.

### Program 2: `task_summary_analyzer.py` (Task Summary and Progress Analyzer)
A separate program that collects its own data (it does **not** read anything from Program 1). It asks how many tasks to analyse, collects title / category / status for each (with validation), then prints: total tasks, completed count, pending count, tasks per category, completion percentage, and lists of pending and completed tasks. Zero tasks and invalid inputs are handled.

## Python Concepts Used

| Concept | Where / how it is used |
|---|---|
| Variables and data types | Strings, ints, floats, dictionaries and lists store task data and counts |
| `input()` / `print()` | All user interaction in both programs |
| Conditionals (`if/elif/else`) | Menu dispatch, validation, status counting |
| Loops (`for`, `while`) | `while True` menu and re-prompt loops; `for` loops to search, count and print |
| Functions, parameters, return values | Small reusable functions such as `get_non_empty_input(prompt)`, `find_task_by_id(task_id)`, `calculate_percentage(completed, total)` |
| Local and global scope | `tasks` and `next_id` are globals in Program 1 (`global next_id` in `add_task`); everything else is local |
| String methods | `.strip()` removes extra spaces, `.title()` formats titles/categories, `.lower()` for case-insensitive search, `.isdigit()` for number checks |
| Lists and list operations | `.append()` adds tasks, `.remove()` deletes tasks, `len()` counts them |
| Tuples | `CATEGORIES` and `STATUSES` are fixed tuples |
| Searching and filtering | ID/title search; list comprehension to filter by category |
| Validation and error handling | Empty-input checks, range checks, invalid ID/menu handling |
| f-strings | All formatted output |

## How to Run Both Programs

Requires Python 3.8 or newer.

```bash
git clone https://github.com/sidrarehman-dev/python-cli-task-manager.git
cd python-cli-task-manager

# Program 1
python task_manager.py

# Program 2
python task_summary_analyzer.py
```
(Use `python3` instead of `python` on macOS/Linux if needed.) Each program runs on its own.

## Sample Input and Output

### Program 1: `task_manager.py`
Menu choices entered: `1` (add task), `2` (display), `7` (count), `8` (exit). Menu text is trimmed for brevity.

```text

...
```
Full actual run (captured):

```text
===== CLI TASK MANAGER =====
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
Enter your choice (1-8): 
--- Add a New Task ---
Enter task title: Enter task description: Select a category:
  1. Study
  2. Work
  3. Personal
  4. Health
Enter your choice: Task added successfully with ID 1.

===== CLI TASK MANAGER =====
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
Enter your choice (1-8): 
--- Add a New Task ---
Enter task title: Enter task description: Select a category:
  1. Study
  2. Work
  3. Personal
  4. Health
Enter your choice: Task added successfully with ID 2.

===== CLI TASK MANAGER =====
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
Enter your choice (1-8): 
--- Update Task Status ---
Enter task ID: Select new status:
  1. Pending
  2. Completed
Enter your choice: Task 1 status updated to Completed.

===== CLI TASK MANAGER =====
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
Enter your choice (1-8): 
--- All Tasks ---
ID: 1 | Title: Finish Report | Description: Write the final report | Category: Work | Status: Completed
ID: 2 | Title: Read Chapter 3 | Description: Study for exam | Category: Study | Status: Pending

===== CLI TASK MANAGER =====
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
Enter your choice (1-8): 
--- Task Count ---
Total tasks    : 2
Pending tasks  : 1
Completed tasks: 1

===== CLI TASK MANAGER =====
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
Enter your choice (1-8): Thank you for using CLI Task Manager. Goodbye!
```

### Program 2: `task_summary_analyzer.py`

```text
===== TASK SUMMARY AND PROGRESS ANALYZER =====
How many tasks do you want to analyze? 
Enter details for task 1:
  Task 1 title:   Category (Study/Work/Personal/Health):   Status (Pending/Completed): 
Enter details for task 2:
  Task 2 title:   Category (Study/Work/Personal/Health):   Status (Pending/Completed): 
Enter details for task 3:
  Task 3 title:   Category (Study/Work/Personal/Health):   Status (Pending/Completed): 
========== TASK SUMMARY REPORT ==========
Total tasks          : 3
Completed tasks      : 1
Pending tasks        : 2
Tasks per category:
  Study: 1
  Work: 1
  Personal: 0
  Health: 1
Completion percentage: 33.33%

Pending tasks:
  - Read Chapter 3
  - Go Jogging

Completed tasks:
  - Submit Report
```

## Unit Cases & Test Cases with Test Results

All tests were **executed** by running each program with scripted input (piped to standard input) and checking the output. Result: **31 of 31 tests passed.**

In the Input column, `→` separates the values typed by the user, in order (one value per `input()` call). `(empty)` means the user just pressed Enter.
For Program 1 each run ends by choosing menu option `8` (Exit).

### Program 1: `task_manager.py`

| ID | Test Scenario | Input (in order typed) | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| P1-01 | Add a valid task | 1 → Finish Report → Write final report → 2 → 2 → 8 | Output contains: Task added successfully with ID 1. | Output matched expected result | Pass |
| P1-02 | Empty title, then valid | 1 → (empty) → Buy Milk → Desc → 3 → 8 | Output contains: cannot be empty; Task added successfully | Output matched expected result | Pass |
| P1-03 | Empty description, then valid | 1 → Title → (spaces) → Desc ok → 1 → 8 | Output contains: cannot be empty; Task added successfully | Output matched expected result | Pass |
| P1-04 | Invalid category (9, abc), then valid | 1 → Gym → Leg day → 9 → abc → 4 → 8 | Output contains: Invalid choice; Task added successfully | Output matched expected result | Pass |
| P1-05 | Display tasks when list empty | 2 → 8 | Output contains: No tasks available. | Output matched expected result | Pass |
| P1-06 | Display tasks after adding | 1 → Read Book → Chapter 3 → 1 → 2 → 8 | Output contains: ID: 1; Read Book; Study; Pending | Output matched expected result | Pass |
| P1-07 | Search existing task by ID | 1 → Read Book → Chapter 3 → 1 → 3 → 1 → 8 | Output contains: Found 1 matching task; Read Book | Output matched expected result | Pass |
| P1-08 | Search existing task by title | 1 → Read Book → Chapter 3 → 1 → 3 → read → 8 | Output contains: Found 1 matching task; Read Book | Output matched expected result | Pass |
| P1-09 | Search non-existing task | 1 → Read Book → Chapter 3 → 1 → 3 → 99 → 8 | Output contains: Task not found. | Output matched expected result | Pass |
| P1-10 | Update status to Completed | 1 → Read Book → Chapter 3 → 1 → 4 → 1 → 2 → 2 → 8 | Output contains: status updated to Completed; Status: Completed | Output matched expected result | Pass |
| P1-11 | Update status: invalid ID | 4 → abc → 4 → 55 → 8 | Output contains: must be a positive number; No task found with ID 55 | Output matched expected result | Pass |
| P1-12 | Update status: invalid status choice then valid | 1 → A → B → 1 → 4 → 1 → 7 → 1 → 8 | Output contains: Invalid choice; status updated to Pending | Output matched expected result | Pass |
| P1-13 | Delete an existing task | 1 → Old Task → x → 3 → 5 → 1 → 2 → 8 | Output contains: deleted successfully; No tasks available. | Output matched expected result | Pass |
| P1-14 | Delete non-existing task | 5 → 7 → 8 | Output contains: No task found with ID 7 | Output matched expected result | Pass |
| P1-15 | Display by category (match only) | 1 → Study A → d → 1 → 1 → Work A → d → 2 → 6 → 1 → 8 | Output contains: Study A | Output matched expected result | Pass |
| P1-16 | Display by category with none | 6 → 4 → 8 | Output contains: No tasks found in the Health category. | Output matched expected result | Pass |
| P1-17 | Count tasks (2 total, 1 completed) | 1 → A → d → 1 → 1 → B → d → 2 → 4 → 1 → 2 → 7 → 8 | Output contains: Total tasks    : 2; Pending tasks  : 1; Completed tasks: 1 | Output matched expected result | Pass |
| P1-18 | Invalid menu option (0, 9, x, blank) | 0 → 9 → x → (empty) → 8 | Output contains: Invalid menu choice; Goodbye | Output matched expected result | Pass |
| P1-19 | Exit the application | 8 | Output contains: Goodbye! | Output matched expected result | Pass |
| P1-20 | Unique IDs after delete (IDs not reused) | 1 → A → d → 1 → 1 → B → d → 1 → 5 → 2 → 1 → C → d → 1 → 2 → 8 | Output contains: Task added successfully with ID 3. | Output matched expected result | Pass |

### Program 2: `task_summary_analyzer.py`

| ID | Test Scenario | Input (in order typed) | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| P2-01 | Multiple valid tasks (3) | 3 → a → Study → Pending → b → Work → Completed → c → Health → Pending | Output contains: Total tasks          : 3; Completed tasks      : 1; Pending tasks        : 2; 33.33% | Output matched expected result | Pass |
| P2-02 | Zero tasks | 0 | Output contains: No tasks to analyze. | Output matched expected result | Pass |
| P2-03 | Empty title then valid | 1 → (empty) → Real → Work → Completed | Output contains: title cannot be empty; Total tasks          : 1 | Output matched expected result | Pass |
| P2-04 | Invalid category then valid | 1 → T → Hobby → Study → Pending | Output contains: Invalid input; Study: 1 | Output matched expected result | Pass |
| P2-05 | Invalid status then valid | 1 → T → Work → Done → Completed | Output contains: Invalid input; Completed tasks      : 1 | Output matched expected result | Pass |
| P2-06 | All completed (100%) | 2 → a → Work → Completed → b → Study → Completed | Output contains: 100.00%; Pending tasks        : 0 | Output matched expected result | Pass |
| P2-07 | All pending (0%) | 2 → a → Work → Pending → b → Study → Pending | Output contains: 0.00%; Completed tasks      : 0 | Output matched expected result | Pass |
| P2-08 | Mixed completed/pending (50%) | 4 → a → Work → Pending → b → Study → Completed → c → Health → Pending → d → Personal → Completed | Output contains: 50.00% | Output matched expected result | Pass |
| P2-09 | Multiple tasks in same category | 3 → a → Work → Pending → b → Work → Completed → c → Work → Pending | Output contains: Work: 3; Study: 0 | Output matched expected result | Pass |
| P2-10 | Invalid task count (abc, -2) then 0 | abc → -2 → 0 | Output contains: Please enter a whole number; No tasks to analyze. | Output matched expected result | Pass |
| P2-11 | Case-insensitive input (' study ', 'COMPLETED') | 1 → x →  study  → COMPLETED | Output contains: Study: 1; Completed tasks      : 1 | Output matched expected result | Pass |

## Author Details

- **Name:** Sidra Rehman
- **GitHub Username:** sidrarehman-dev
- **GitHub Repository URL:** https://github.com/sidrarehman-dev/python-cli-task-manager
- **Email Address:** sidrarehman.dev@gmail.com
