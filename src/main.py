from src.services import TodoService, TaskNotFoundError, InvalidTaskError, NoChangesError, StatusUpdateError
from src.models import Task

def print_task(task: Task):
    """Helper function to print a single task in a formatted way."""
    print("------------------------------------")
    print(f"ID: {task.id} | Status: {task.status}")
    print(f"Title: {task.title}")
    print(f"Description: {task.description}")
    print("------------------------------------")

def main():
    """
    Main function to run the CLI application loop.
    It handles user input and calls the appropriate service methods.
    """
    service = TodoService()
    print("Welcome to the Evolution of Todo CLI!")
    print("Commands: add, view, update, delete, mark, help, exit")

    while True:
        command_line = input("> ").strip().lower().split(maxsplit=1)
        if not command_line:
            continue
            
        command = command_line[0]
        args_str = command_line[1] if len(command_line) > 1 else ""

        try:
            if command == "exit":
                print("Goodbye!")
                break
            elif command == "help":
                print("\nAvailable Commands:")
                print("  add                - Add a new task. Prompts for title and description.")
                print("  view               - View all tasks.")
                print("  update <id>        - Update a task's title or description.")
                print("  delete <id>        - Delete a task by its ID.")
                print("  mark <id> <status> - Mark a task as 'complete' or 'incomplete'.")
                print("  help               - Display this help message.")
                print("  exit               - Exit the application.\n")
            elif command == "add":
                title = input("Enter task title: ").strip()
                description = input("Enter task description (optional): ").strip()
                task = service.add_task(title, description)
                print(f"Success: Task added with ID {task.id}.")
            elif command == "view":
                tasks = service.view_tasks()
                if not tasks:
                    print("To-do list is empty.")
                else:
                    for task in tasks:
                        print_task(task)
            elif command == "update":
                if not args_str:
                    print("Error: Please provide a task ID.")
                    continue
                try:
                    task_id = int(args_str)
                except ValueError:
                    print("Error: Invalid ID format. Please provide an integer.")
                    continue

                print("Enter new title (leave blank to keep current):")
                new_title = input().strip()
                new_title = new_title if new_title != "" else None
                
                print("Enter new description (leave blank to keep current):")
                new_desc = input().strip()
                new_desc = new_desc if new_desc != "" else None

                service.update_task(task_id, new_title, new_desc)
                print(f"Success: Task with ID {task_id} updated.")
            elif command == "mark":
                parts = args_str.split()
                if len(parts) != 2:
                    print("Error: Usage: mark <id> <status ('complete' or 'incomplete')>")
                    continue
                try:
                    task_id = int(parts[0])
                except ValueError:
                    print("Error: Invalid ID format. Please provide an integer.")
                    continue
                status = parts[1]
                service.update_task_status(task_id, status)
                print(f"Success: Task {task_id} marked as {status}.")
            elif command == "delete":
                if not args_str:
                    print("Error: Please provide a task ID.")
                    continue
                try:
                    task_id = int(args_str)
                except ValueError:
                    print("Error: Invalid ID format. Please provide an integer.")
                    continue
                service.delete_task(task_id)
                print(f"Success: Task with ID {task_id} deleted.")
            else:
                print(f"Unknown command: '{command}'. Type 'help' for a list of commands.")

        except (TaskNotFoundError, InvalidTaskError, NoChangesError, StatusUpdateError) as e:
            print(f"Error: {e}")
        except ValueError:
            print("Error: Invalid input. Please check your command and arguments.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()