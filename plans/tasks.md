# Tasks: Phase I Todo Application

**Input**: `plans/implementation-plan.md`, `specs-history/*.md`
**Prerequisites**: A Python project configured with `uv` and a `src` directory.

**Organization**: Tasks are grouped by feature, treated as a User Story, to enable incremental implementation.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)
- Include exact file paths in descriptions.

---

## Phase 1: Setup

**Purpose**: Verify the project's basic structure.

- [ ] T001 Verify `pyproject.toml` is configured with project name and `pydantic` dependency.
- [ ] T002 Verify the `src` directory exists for source code.
- [ ] T003 Create empty file `src/models.py` for the domain model.
- [ ] T004 Create empty file `src/services.py` for the application service.
- [ ] T005 Create empty file `src/main.py` for the CLI.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core data model and service structure that all features depend on.

- [ ] T006 [P] Implement the `Task` data model in `src/models.py` with fields for id, title, description, and status, as per the plan.
- [ ] T007 [P] Define custom exceptions (`TaskNotFoundError`, `InvalidTaskError`, etc.) in `src/services.py`.
- [ ] T008 Implement the `TodoService` class structure in `src/services.py`, including the `__init__` method with an in-memory dictionary for tasks. (Depends on T007)
- [ ] T009 Implement the basic CLI loop and command parser in `src/main.py` that can handle `exit` and unrecognized commands.

**Checkpoint**: Foundation ready. Feature implementation can begin.

---

## Phase 3: User Story 1 - Add Task 🎯 MVP

**Goal**: Allow a user to add a new task to the list.
**Independent Test**: Run the app, use the `add` command, then `view` (once implemented) to see the new task.

### Implementation for User Story 1

- [ ] T010 [US1] Implement the `add_task` method in `src/services.py` to create a task and add it to the in-memory dictionary. (Depends on T008)
- [ ] T011 [US1] Add the `add` command to the CLI in `src/main.py`, prompting for title and description and calling the `add_task` service method. (Depends on T010)

**Checkpoint**: `add` command is functional.

---

## Phase 4: User Story 2 - View Tasks

**Goal**: Allow a user to see all current tasks.
**Independent Test**: Run the app, `add` one or more tasks, then use the `view` command to see them listed.

### Implementation for User Story 2

- [ ] T012 [US2] Implement the `view_tasks` method in `src/services.py` to return all tasks. (Depends on T008)
- [ ] T013 [US2] Add the `view` command to the CLI in `src/main.py` to call the `view_tasks` service method and print the formatted results. (Depends on T012)

**Checkpoint**: `view` command is functional.

---

## Phase 5: User Story 3 - Update Task

**Goal**: Allow a user to modify an existing task's title or description.
**Independent Test**: Run the app, `add` a task, `view` it, `update` it, then `view` again to see the changes.

### Implementation for User Story 3

- [ ] T014 [US3] Implement the `update_task` method in `src/services.py`. (Depends on T008)
- [ ] T015 [US3] Add the `update` command to the CLI in `src/main.py`. (Depends on T014)

**Checkpoint**: `update` command is functional.

---

## Phase 6: User Story 4 - Mark Task Status

**Goal**: Allow a user to mark a task as "complete" or "incomplete".
**Independent Test**: Run the app, `add` a task, `view` it, `mark` it complete, then `view` again to see the status change.

### Implementation for User Story 4

- [ ] T016 [US4] Implement the `update_task_status` method in `src/services.py`. (Depends on T008)
- [ ] T017 [US4] Add the `mark` command to the CLI in `src/main.py`. (Depends on T016)

**Checkpoint**: `mark` command is functional.

---

## Phase 7: User Story 5 - Delete Task

**Goal**: Allow a user to remove a task.
**Independent Test**: Run the app, `add` two tasks, `delete` one, then `view` to confirm only one remains.

### Implementation for User Story 5

- [ ] T018 [US5] Implement the `delete_task` method in `src/services.py`. (Depends on T008)
- [ ] T019 [US5] Add the `delete` command to the CLI in `src/main.py`. (Depends on T018)

**Checkpoint**: `delete` command is functional.

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final improvements and documentation.

- [ ] T020 [P] Implement the `help` command in `src/main.py` to display a list of available commands and their usage.
- [ ] T021 Final review of all CLI output for clarity and user-friendliness.
- [ ] T022 Update `README.md` with final, verified CLI command examples.

---

## Dependencies & Execution Order

- **Phase 1 (Setup)** must be completed first.
- **Phase 2 (Foundational)** depends on Phase 1. It blocks all User Story phases.
- **User Story Phases (3-7)** depend on Phase 2. They can be implemented in any order, but the suggested order (Add -> View -> Update -> Mark -> Delete) provides a logical progression.
- **Phase 8 (Polish)** should be done last.
