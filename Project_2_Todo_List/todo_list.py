
# Project 2: To-Do List CLI App
# CodeOrbit Tech Internship
# Developed by Zoha Shaikh

import os

# Create an empty list to store tasks
tasks = []

# Set the file location for storing tasks
FILE_NAME = os.path.join(os.path.dirname(__file__), "tasks.txt")


# Save all tasks to a text file
def save_tasks():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")


# Load previously saved tasks
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                tasks.append(line.strip())


# Load saved tasks when the program starts
load_tasks()

# Display application heading
print("==============================")
print("       TO-DO LIST APP")
print("==============================")

# Display available options
def show_menu():
    print("\nChoose an option:")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Mark Task as Completed")
    print("5. Exit")


# Add a new task to the list
def add_task():
    task = input("Enter a new task: ").strip()

    if not task:
        print("Task cannot be empty!")
        return

    tasks.append(task)
    save_tasks()
    print("Task added successfully!")

# Display all tasks in a numbered list
def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("\nYour To-Do List:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")


# Remove a task from the list
def remove_task():
    if not tasks:
        print("No tasks available to remove.")
        return

    view_tasks()

    try:
        task_number = int(input("Enter task number to remove: "))

        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1)
            save_tasks()
            print(f"Task removed successfully: {removed_task}")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Invalid input! Please enter a number.")


# Mark a task as completed
def complete_task():
    if not tasks:
        print("No tasks available to complete.")
        return

    view_tasks()

    try:
        task_number = int(input("Enter task number to complete: "))

        if 1 <= task_number <= len(tasks):
            if tasks[task_number - 1].startswith("[Completed] "):
                print("Task is already completed!")
            else:
                tasks[task_number - 1] = "[Completed] " + tasks[task_number - 1]
                save_tasks()
                print("Task marked as completed successfully!")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Invalid input! Please enter a number.")


# Repeat the menu until the user exits
while True:
    show_menu()

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        remove_task()

    elif choice == "4":
        complete_task()

    elif choice == "5":
        print("Thank you for using the To-Do List App!")
        break

    else:
        print("Invalid choice! Please try again.")




