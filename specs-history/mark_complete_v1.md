# Mark Task as Complete / Incomplete

## Version
v1

## Description
This feature allows a user to change the status of a task to either "complete" or "incomplete" (pending).

## Actors
- **User:** The person interacting with the CLI application.

## Inputs
- **Task ID:** (integer) The unique identifier of the task to modify.
- **Status:** (string) The desired new status. Must be one of "complete" or "incomplete".

## Preconditions
- The application is running.
- The task the user wants to modify already exists.

## Core Behavior
1. The user provides the ID of the task and the desired new status.
2. The system finds the task with the matching ID.
3. The system validates that the new status is a valid option.
4. If the new status is different from the current status, the system updates the task's status field.
5. The changes are saved to the in-memory task object.

## Business Rules
- The provided status must be either "complete" or "incomplete". Other values are invalid.
- The system should not perform an update if the task's current status is already the same as the desired new status.

## Edge Cases
- The user provides an ID for a non-existent task.
- The user provides an invalid status string (e.g., "done", "finished").
- The user tries to mark a task as "complete" that is already complete.
- The user provides an invalid ID format.

## Output / User Feedback
- **Success:** A confirmation message is displayed. Example: `Success: Task 1 marked as complete.`
- **Failure (Not Found):** An error message is displayed if the task ID does not exist. Example: `Error: Task with ID 99 not found.`
- **Failure (Invalid Status):** An error message is displayed for invalid status values. Example: `Error: Invalid status. Use 'complete' or 'incomplete'.`
- **Failure (No Change):** An error message is displayed if the task is already in the desired state. Example: `Error: Task 1 is already complete.`

## Acceptance Criteria
1. **Given** a task with ID `1` has a status of "incomplete",
   **When** the user requests to mark task `1` as "complete",
   **Then** the task's status is changed to "complete",
   **And** a success message is displayed.

2. **Given** a task with ID `2` has a status of "complete",
   **When** the user requests to mark task `2` as "incomplete",
   **Then** the task's status is changed to "incomplete",
   **And** a success message is displayed.

3. **Given** a task with ID `1` has a status of "complete",
   **When** the user requests to mark task `1` as "complete" again,
   **Then** the task's status is not changed,
   **And** an error message indicating no change was made is displayed.

4. **Given** a task with ID `1` exists,
   **When** the user requests to change the status to "finished",
   **Then** the task's status is not changed,
   **And** an error message about the invalid status value is displayed.