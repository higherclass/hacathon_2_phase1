# Add Task

## Version
v1

## Description
This feature allows a user to add a new task to their to-do list. The task is stored in memory and is assigned a new, unique ID.

## Actors
- **User:** The person interacting with the CLI application.

## Inputs
- **Title:** (string) The title of the task.
- **Description:** (string) A detailed description of the task.

## Preconditions
- The application is running.

## Core Behavior
1. The system prompts the user to enter a title for the new task.
2. The system prompts the user to enter a description for the new task.
3. Upon receiving the inputs, the system creates a new task object.
4. The system assigns a unique numeric ID to the task.
5. The task is given a default status of "incomplete".
6. The task is added to the in-memory list of tasks.

## Business Rules
- A task `Title` is mandatory and cannot be empty or contain only whitespace.
- A task `Description` is optional.
- Task IDs must be unique and should not be reused during a single application session.
- The status of a newly created task must always be "incomplete" (or "pending").

## Edge Cases
- The user provides an empty string for the title.
- The user provides a title consisting only of whitespace characters.
- The user provides a very long title or description.

## Output / User Feedback
- **Success:** The system will print a confirmation message, including the unique ID of the newly created task. Example: `Success: Task added with ID 1.`
- **Failure (Invalid Title):** If the title is invalid, the system will print a clear error message. Example: `Error: Task title cannot be empty.`

## Acceptance Criteria
1. **Given** the user is in the application,
   **When** they choose to add a task and provide a valid title "Buy milk" and a description "Get 2% milk",
   **Then** a new task is created with a unique ID, the specified content, and a status of "incomplete",
   **And** a success message is displayed to the user.

2. **Given** the user is in the application,
   **When** they choose to add a task and provide an empty title,
   **Then** no task is created,
   **And** an error message about the empty title is displayed to the user.