# Phase I Implementation Plan

## 1. Architectural Overview

The system will be built using a clean, three-layer architecture to ensure separation of concerns, as mandated by the project constitution. This promotes testability and modularity.

-   **Domain Layer:** The core of the application. It will contain the `Task` data model, which is completely independent of any other layer.
-   **Application (Service) Layer:** This layer will orchestrate the application's business logic. It will contain the `TodoService`, which manages the in-memory collection of tasks and implements all operations defined in the feature specs (add, delete, update, etc.).
-   **Presentation (CLI) Layer:** The outermost layer. This will be a simple command-line interface (CLI) responsible for parsing user input, invoking the appropriate methods on the `TodoService`, and displaying the results to the user.

This architecture ensures that the core business logic is decoupled from the user interface, making the system easier to maintain and adapt for future phases (e.g., a web UI).

## 2. Core Domain Model (Conceptual)

The central entity of this project is the **Task**.

-   **Entity:** `Task`
-   **Attributes:**
    -   `id`: A unique numeric identifier for the task (managed by the Application Layer).
    -   `title`: A mandatory string representing the task's name.
    -   `description`: An optional string providing more details about the task.
    -   `status`: The current state of the task, either "incomplete" or "complete".
-   **Relationships:** A `Task` is a standalone entity with no relationships to other domain models in Phase I.

## 3. Module Breakdown

The Python source code will be organized into the following modules within the `src/` directory:

-   `src/models.py`:
    -   **Responsibility:** Defines the `Task` data model (e.g., as a Pydantic `BaseModel` or a dataclass) to formalize the structure of a task. This corresponds to the Core Domain Model.

-   `src/services.py`:
    -   **Responsibility:** Contains the `TodoService` class. This class will manage an in-memory dictionary of tasks and expose public methods for all business operations (e.g., `add_task`, `delete_task`, `update_task_status`). It is the sole component responsible for mutating application state.

-   `src/main.py`:
    -   **Responsibility:** Serves as the application's entry point and provides the CLI. It contains the main application loop, parses user commands, calls the appropriate methods on the `TodoService`, and handles all console input and output. It will also be responsible for catching exceptions from the service layer and displaying user-friendly error messages.

## 4. Data Flow & State Management

-   **State:** The application's entire state will be held within a single `TodoService` instance. This instance will maintain a private dictionary (`_tasks: Dict[int, Task]`) that maps task IDs to `Task` objects.
-   **Data Flow:**
    1.  The `main.py` CLI captures a user command (e.g., "add").
    2.  The CLI calls the corresponding method on the `TodoService` instance (e.g., `service.add_task(...)`).
    3.  The `TodoService` performs the business logic, mutating its internal `_tasks` dictionary.
    4.  The service returns a result (e.g., the newly created `Task` object) or raises an exception.
    5.  The CLI receives the result and prints a formatted success or error message to the console.
-   **Lifecycle:** All state is ephemeral and exists only in memory. It is created when the application starts and is destroyed when it exits.

## 5. CLI Interaction Flow

The CLI will operate on a simple Read-Execute-Print Loop (REPL):

1.  **Prompt:** The application displays a prompt `> `.
2.  **Read:** It waits for and reads a line of user input.
3.  **Execute:** The input string is parsed to identify a command (e.g., `add`, `delete`) and its arguments (e.g., task ID).
    -   Based on the command, the corresponding `TodoService` method is called.
    -   For commands requiring more data (like `add`), the CLI will prompt the user for the necessary information (title, description).
4.  **Print:** The CLI prints the feedback from the service layer, whether it's a success message, a list of tasks, or an error message.
5.  **Loop:** The process repeats from step 1 until the user enters the `exit` command.

## 6. Mapping: Specs → Modules

| Feature Specification              | Primary Presentation Module | Primary Logic Module |
| ---------------------------------- | --------------------------- | -------------------- |
| `add_task_v1.md`                   | `src/main.py`               | `src/services.py`    |
| `delete_task_v1.md`                | `src/main.py`               | `src/services.py`    |
| `update_task_v1.md`                | `src/main.py`               | `src/services.py`    |
| `view_tasks_v1.md`                 | `src/main.py`               | `src/services.py`    |
| `mark_complete_v1.md`              | `src/main.py`               | `src/services.py`    |

## 7. Phase I Completion Criteria

Phase I will be considered complete when all of the following criteria are met:

1.  All five feature specifications (`add`, `delete`, `update`, `view`, `mark`) are fully implemented and functional according to their v1 specs.
2.  The application is a standalone, runnable Python CLI application.
3.  The implementation strictly follows the 3-layer architecture defined in this plan.
4.  No data persistence is implemented; all state is in-memory.
5.  All user interactions, including error handling, align with the "Output / User Feedback" sections of the feature specifications.
6.  The project structure adheres to the `uv`-compatible standard with a `pyproject.toml`.
