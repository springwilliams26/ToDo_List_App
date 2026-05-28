# To-Do List Application
# This program allows users to add, view, and delete tasks from a list.

tasks = []


def display_menu():
    """Display the main menu options."""
    print("\nWelcome to the Python To-Do List App")
    print("1 - Add Task")
    print("2 - View Tasks")
    print("3 - Delete Task")
    print("4 - Quit")


def add_task():
    """Add a new task to the task list."""
    task = input("Enter a new task: ")

    if task.strip() == "":
        print("Task cannot be empty.")
    else:
        tasks.append(task)
        print(f"Task added: {task}")


def view_tasks():
    """Display all tasks in the task list."""
    if len(tasks) == 0:
        print("There are no tasks to view.")
    else:
        print("\nYour Tasks:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")


def delete_task():
    """Delete a task by its number."""
    if len(tasks) == 0:
        print("There are no tasks to delete.")
        return

    view_tasks()

    try:
        task_number = int(input("Enter the task number to delete: "))
        
        if task_number < 1 or task_number > len(tasks):
            raise IndexError

        deleted_task = tasks.pop(task_number - 1)

    except ValueError:
        print("Invalid input. Please enter a number.")

    except IndexError:
        print("That task number does not exist.")

    else:
        print(f"Deleted task: {deleted_task}")

    finally:
        print("Delete task process complete.")


def main():
    """Run the main application loop."""
    while True:
        display_menu()

        choice = input("Choose an option: ")

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            delete_task()

        elif choice == "4":
            print("Thank you for using the To-Do List App. Goodbye!")
            break

        else:
            print("Invalid menu option. Please choose 1, 2, 3, or 4.")


main()