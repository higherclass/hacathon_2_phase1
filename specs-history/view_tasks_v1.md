# View Task List

## Version
v1

## Description
This feature allows a user to see a formatted list of all tasks currently in their to-do list.

## Actors
- **User:** The person interacting with the CLI application.

## Inputs
- (None)

## Preconditions
- The application is running.

## Core Behavior
1. The user initiates the "view" command.
2. The system retrieves all task objects from the in-memory list.
3. The system formats the tasks for display, showing the ID, status, title, and description for each task.
4. The system prints the formatted list to the console.
5. If no tasks exist, the system prepares a message indicating the list is empty.

## Business Rules
- All tasks currently in memory must be displayed.
- The display format must be consistent and human-readable.

## Edge Cases
- The user requests to view tasks when the to-do list is empty.

## Output / User Feedback
- **Success (Tasks Exist):** A formatted list of all tasks is printed to the console. Example:
  ```
  ------------------------------------
  ID: 1 | Status: pending
  Title: Buy groceries
  Description: Milk, bread, eggs
  ------------------------------------
  ID: 2 | Status: completed
  Title: Walk the dog
  Description: 30-minute walk
  ------------------------------------
  ```
- **Success (No Tasks):** A message is printed indicating the list is empty. Example: `To-do list is empty.`

## Acceptance Criteria
1. **Given** that two tasks exist in the system,
   **When** the user requests to view the task list,
   **Then** both tasks are displayed in a clear, formatted way.

2. **Given** that no tasks exist in the system,
   **When** the user requests to view the task list,
   **Then** a message indicating the list is empty is displayed.