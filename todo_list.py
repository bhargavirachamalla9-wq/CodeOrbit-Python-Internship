# Task 2: To-Do List CLI App
# Add, view, and remove tasks. Tasks are saved in tasks.txt.

FILE_NAME = "tasks.txt"


def load_tasks():
    """Load saved tasks from the text file."""
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    """Save the current task list to the text file."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")


def view_tasks(tasks):
    """Display tasks with numbers."""
    if not tasks:
        print("\nYour to-do list is empty.")
        return
    print("\n--- YOUR TO-DO LIST ---")
    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task}")


def add_task(tasks):
    """Ask the user for a task and add it to the list."""
    task = input("Enter a task: ").strip()
    if task:
        tasks.append(task)
        save_tasks(tasks)
        print("Task added successfully.")
    else:
        print("Task cannot be empty.")


def remove_task(tasks):
    """Remove a task using its displayed number."""
    view_tasks(tasks)
    if not tasks:
        return
    try:
        number = int(input("Enter the task number to remove: "))
        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)
            save_tasks(tasks)
            print(f'Removed: "{removed}"')
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid whole number.")


def main():
    tasks = load_tasks()
    while True:
        print("\n===== TO-DO LIST MENU =====")
        print("1. Add task")
        print("2. View tasks")
        print("3. Remove task")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            save_tasks(tasks)
            print("Your tasks are saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
