# Delete Task

## Version
v1

## Description
This feature allows a user to permanently remove a task from their to-do list using its unique ID.

## Actors
- **User:** The person interacting with the CLI application.

## Inputs
- **Task ID:** (integer) The unique identifier of the task to be deleted.

## Preconditions
- The application is running.
- At least one task exists in the list that the user might want to delete.

## Core Behavior
1. The user provides the ID of the task they wish to delete.
2. The system searches for a task with a matching ID in the in-memory list.
3. If the task is found, it is removed from the list.
4. If the task is not found, the system prepares an error message.

## Business Rules
- The provided Task ID must correspond to an existing task.
- Deleting a task is a permanent action for the current session.

## Edge Cases
- The user provides an ID for a task that does not exist.
- The user provides an ID in an invalid format (e.g., text instead of a number).
- The user provides a negative number for the ID.
- The to-do list is empty.

## Output / User Feedback
- **Success:** The system will print a confirmation message. Example: `Success: Task with ID 1 deleted.`
- **Failure (Not Found):** If no task with the given ID exists, the system will print an error message. Example: `Error: Task with ID 99 not found.`
- **Failure (Invalid Format):** If the ID format is invalid, the system will print an error message. Example: `Error: Invalid ID format. Please provide an integer.`

## Acceptance Criteria
1. **Given** a task with ID `5` exists,
   **When** the user requests to delete task `5`,
   **Then** the task is removed from the system,
   **And** a success message is displayed.

2. **Given** no task with ID `99` exists,
   **When** the user requests to delete task `99`,
   **Then** the system state remains unchanged,
   **And** an error message indicating the task was not found is displayed.

3. **Given** the user is in the application,
   **When** they request to delete a task using an invalid ID like "abc",
   **Then** the system state remains unchanged,
   **And** an error message about the invalid format is displayed.