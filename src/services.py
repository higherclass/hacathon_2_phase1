from typing import Dict, List, Optional
from .models import Task, TaskStatus

class TaskNotFoundError(Exception):
    """Custom exception for when a task is not found."""
    pass

class InvalidTaskError(Exception):
    """Custom exception for invalid task data, e.g., empty title."""
    pass

class NoChangesError(Exception):
    """Custom exception for when an update provides no new data."""
    pass

class StatusUpdateError(Exception):
    """Custom exception for errors during status updates."""
    pass

class TodoService:
    """
    Manages all business logic for the to-do list application.
    This service operates entirely in-memory.
    """
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Adds a new task to the list.
        Corresponds to spec: add_task_v1.md
        """
        if not title or not title.strip():
            raise InvalidTaskError("Task title cannot be empty.")
        
        new_task = Task(id=self._next_id, title=title, description=description, status="incomplete")
        self._tasks[self._next_id] = new_task
        self._next_id += 1
        return new_task

    def view_tasks(self) -> List[Task]:
        """
        Returns a list of all tasks.
        Corresponds to spec: view_tasks_v1.md
        """
        return list(self._tasks.values())

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Task:
        """
        Updates a task's title and/or description.
        Corresponds to spec: update_task_v1.md
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task with ID {task_id} not found.")

        if title is None and description is None:
            raise NoChangesError("No new information provided for update.")

        task = self._tasks[task_id]
        
        updated = False
        if title is not None:
            if not title.strip():
                raise InvalidTaskError("Task title cannot be empty.")
            if task.title != title.strip():
                task.title = title.strip()
                updated = True
            
        if description is not None:
            if task.description != description:
                task.description = description
                updated = True
        
        if not updated: # If both title and description were provided but were identical to existing
            raise NoChangesError("No changes detected for the provided data.")
            
        return task

    def update_task_status(self, task_id: int, status: str) -> Task:
        """
        Updates a task's status to 'complete' or 'incomplete'.
        Corresponds to spec: mark_complete_v1.md
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task with ID {task_id} not found.")
            
        if status not in ("complete", "incomplete"):
             raise StatusUpdateError("Invalid status. Use 'complete' or 'incomplete'.")

        task = self._tasks[task_id]
        if task.status == status:
            raise StatusUpdateError(f"Task {task_id} is already {status}.")
            
        task.status = status
        return task

    def delete_task(self, task_id: int) -> None:
        """
        Deletes a task by its ID.
        Corresponds to spec: delete_task_v1.md
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task with ID {task_id} not found.")
        del self._tasks[task_id]
