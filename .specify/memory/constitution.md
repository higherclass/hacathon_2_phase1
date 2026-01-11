<!--
Sync Impact Report:
- Version change: 0.0.0 -> 1.0.0
- List of modified principles: All principles updated for the new project.
- Added sections: All sections added.
- Removed sections: None
- Templates requiring updates: None, this is the first version.
- Follow-up TODOs: None
-->
# Evolution of Todo – Phase I Constitution

## Core Principles

### I. Spec-Driven Development (SDD)
All development MUST be driven by specifications. No code is written or modified without a corresponding, approved spec. Specs are the single source of truth for all features and functionality.

### II. Agentic Workflow
This project is developed and maintained by an AI agent (Claude Code). All interactions, including feature requests and bug fixes, MUST be channeled through refining specifications. Manual code edits are strictly forbidden.

### III. Clean Architecture
The codebase MUST follow clean architecture principles, ensuring a separation of concerns between business logic, application logic, and infrastructure. This promotes modularity, testability, and maintainability.

### IV. In-Memory & Constraint-Based
The application state is exclusively in-memory. No persistence layers (files, databases) are allowed in Phase I. All code MUST adhere to the project constraints, including Python 3.13+ and the use of `uv`.

### V. Naming Conventions
Code and spec identifiers MUST be clear, descriptive, and consistent. Follow standard Python (PEP 8) naming conventions. Feature specs MUST be named `<feature_name>_v<version>.md`.

## Development Workflow

All development MUST follow this mandatory sequence:
1.  **Constitution Update:** Ensure any foundational changes are reflected here.
2.  **Feature Specs:** Write detailed, versioned specs for each feature.
3.  **Architecture Plan:** Generate an architecture plan based on the specs.
4.  **Code Generation:** Generate Python code exclusively from the specs.
5.  **Validation:** Verify all acceptance criteria are met through testing.

## Governance

This Constitution is the supreme governing document for this project. Any proposed changes to these principles require a formal amendment, review, and a version bump. All development activities and reviews must validate compliance with this constitution.

**Version**: 1.0.0 | **Ratified**: 2026-01-02 | **Last Amended**: 2026-01-02