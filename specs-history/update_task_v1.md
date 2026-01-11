# Update Task

## Version
v1

## Description
This feature allows a user to modify the title and/or description of an existing task, identified by its unique ID.

## Actors
- **User:** The person interacting with the CLI application.

## Inputs
- **Task ID:** (integer) The unique identifier of the task to update.
- **New Title:** (string, optional) The new title for the task.
- **New Description:** (string, optional) The new description for the task.

## Preconditions
- The application is running.
- The task the user wants to update already exists.

## Core Behavior
1. The user provides the ID of the task to update.
2. The system finds the corresponding task.
3. The system prompts the user for a new title and a new description.
4. If the user provides a new title, the system updates the task's title.
5. If the user provides a new description, the system updates the task's description.
6. The system saves the changes to the in-memory task object.

## Business Rules
- The user must provide a valid ID for an existing task.
- The user must provide either a new title, a new description, or both.
- A task's title cannot be updated to an empty or whitespace-only string.
- If a new value is not provided for a field (e.g., the user leaves the new title blank), the original value for that field is kept.

## Edge Cases
- The user tries to update a task that does not exist.
- The user provides an empty string for the new title.
- The user provides neither a new title nor a new description.
- The user provides an invalid ID format.

## Output / User Feedback
- **Success:** A confirmation message is displayed. Example: `Success: Task 1 updated.`
- **Failure (Not Found):** An error message is displayed if the task ID is not found. Example: `Error: Task with ID 99 not found.`
- **Failure (Invalid Title):** An error message is displayed if the user tries to set an empty title. Example: `Error: Task title cannot be empty.`
- **Failure (No Changes):** An error message is displayed if the user provides no new data. Example: `Error: No new information provided for update.`

## Acceptance Criteria
1. **Given** a task with ID `1` exists with title "Old Title",
   **When** the user requests to update task `1` with a new title "New Title",
   **Then** the task's title is changed to "New Title",
   **And** a success message is displayed.

2. **Given** a task with ID `1` exists with description "Old Description",
   **When** the user requests to update task `1` with only a new description "New Description",
   **Then** the task's description is changed to "New Description" and the title remains unchanged,
   **And** a success message is displayed.

3. **Given** a task with ID `1` exists,
   **When** the user tries to update its title to an empty string,
   **Then** the task is not changed,
   **And** an error message about the invalid title is displayed.