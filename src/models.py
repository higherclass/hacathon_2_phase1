from typing import Literal
from pydantic import BaseModel, Field

# Using Literal type to enforce specific status values, aligning with spec requirements.
# Status will be 'incomplete' or 'complete' as per specs
TaskStatus = Literal["incomplete", "complete"]

class Task(BaseModel):
    """
    Represents a single task in the to-do list.
    - id: A unique identifier for the task.
    - title: The name or title of the task. Must not be empty.
    - description: A detailed description of the task.
    - status: The current state of the task, either 'incomplete' or 'complete'.
    """
    id: int
    title: str = Field(..., min_length=1, strip_whitespace=True)
    description: str = "" # Default to empty string if not provided
    status: TaskStatus = "incomplete"