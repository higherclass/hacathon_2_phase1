# Working with Claude Code

This document outlines the rules and guidelines for interacting with Claude Code, the AI agent responsible for the development of this project. Adherence to these guidelines is mandatory to ensure the integrity of the Spec-Driven Development process.

## The Golden Rule: Don't Touch the Code

**You MUST NOT manually edit, modify, or write any Python source code.**

This project follows a strict agentic workflow. The AI agent, Claude Code, is the sole author of the implementation. Your role is to guide the agent by providing and refining specifications. Any direct manipulation of the code compromises the project's core principles.

## How to Make Changes

All changes—new features, bug fixes, refactoring—are initiated through specifications.

1.  **Refine the Spec:** To change behavior, update the relevant feature spec in `specs-history/`. If it's a new feature, create a new spec file.
2.  **Be Specific:** Provide clear, unambiguous acceptance criteria, business rules, and edge cases. The quality of the output depends entirely on the quality of the input.
3.  **Instruct the Agent:** After refining a spec, instruct Claude Code to re-generate the implementation for that specific part of the system.

## Prompting Guidelines

When instructing the agent:

-   **Be Explicit:** Clearly state your intent. "Implement the feature described in `add_task_v2.md`."
-   **Reference the Source of Truth:** Always refer to the specific spec file(s) that should be used.
-   **Review the Output:** After the agent generates the code, review it to ensure it meets the spec's requirements. If it doesn't, refine the spec and ask for regeneration.

## Regeneration Rules

-   **Targeted Regeneration:** Ask the agent to regenerate specific parts of the application (e.g., "Regenerate the `TodoService` based on `update_task_v2.md`").
-   **Full Regeneration:** In cases of major architectural changes, you can request a full regeneration of the project, but this should be rare.

By following these rules, we maintain a clean, consistent, and spec-driven codebase where the implementation is always a direct reflection of its design.
