# Implementation Plan: Todo Console App - Phase I

**Branch**: `001-todo-cli-crud` | **Date**: 2025-12-28 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/001-todo-cli-crud/spec.md`

## Summary
This plan outlines the technical implementation for a command-line todo application for personal task management. The system will be built in Python and will feature in-memory storage, with a focus on a clean, layered architecture separating models, services, and the CLI view. All features will be accessible via the CLI, and the code will adhere strictly to the project constitution.

## Technical Context
**Language/Version**: Python 3.13+
**Primary Dependencies**: Python Standard Library Only
**Storage**: In-memory Python list of objects
**Testing**: pytest
**Target Platform**: Console/CLI
**Project Type**: Single project (CLI application)
**Performance Goals**: N/A (for this simple application)
**Constraints**: No web frameworks, no databases, console-only interface.
**Scale/Scope**: Single user, ephemeral data.

## Constitution Check
*GATE: All checks passed. The plan is in full compliance with the constitution.*

- [x] **Spec-Driven Development**: A detailed `spec.md` drives this plan.
- [x] **Separation of Concerns**: The architecture explicitly separates models, services, and the CLI view.
- [x] **Testable Components**: Each layer (models, services, views) is designed for independent unit testing.
- [x] **Minimal Dependencies**: The project uses only the Python standard library.
- [x] **CLI-Only Interface**: The design is exclusively for a command-line interface.
- [x] **In-Memory Storage**: Data persistence is handled in memory, with no database or file storage.
- [x] **Python 3.13+ & UV**: The project will adhere to the specified Python version and use UV for dependency management.

## SYSTEM ARCHITECTURE

### High-Level Design
```
┌─────────────────────────────────────────┐
│         CLI Interface (View)            │
│  - Display menus                        │
│  - Get user input                       │
│  - Show task lists                      │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│      Task Service (Controller)          │
│  - add_task()                           │
│  - list_tasks()                         │
│  - update_task()                        │
│  - delete_task()                        │
│  - toggle_complete()                    │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│       Task Model (Data)                 │
│  - Task class                           │
│  - In-memory storage (list)             │
│  - ID generation                        │
└─────────────────────────────────────────┘
```

## Project Structure

### Documentation (this feature)
```text
specs/001-todo-cli-crud/
├── plan.md              # This file
├── research.md          # Research on best practices
├── data-model.md        # Data structures and schemas
├── quickstart.md        # How to run the application
├── contracts/           # CLI interface contracts
│   └── cli-contracts.md
└── tasks.md             # Implementation tasks (generated next)
```

### Source Code (repository root)
```text
src/
├── __init__.py
├── models/
│   ├── __init__.py
│   └── task.py          # Task class, TaskStorage class
├── services/
│   ├── __init__.py
│   └── task_service.py  # TaskService class
├── views/
│   ├── __init__.py
│   └── cli.py           # CLI class
└── main.py              # Application entry point

tests/
├── unit/
│   ├── test_models.py
│   ├── test_services.py
│   └── test_views.py
└── integration/
    └── test_cli_flow.py
```
**Structure Decision**: A single project structure is chosen, as it is a simple CLI application. The code is organized into `models`, `services`, and `views` packages to enforce separation of concerns as mandated by the constitution.

## COMPONENT BREAKDOWN

### 1. MODELS LAYER (`src/models/task.py`)
- **Task Class**:
  - Attributes: `id` (int), `title` (str), `description` (str), `completed` (bool)
  - Methods: `__init__`, `__repr__`, `to_dict()`
  - Validation: Logic for title and description length will be handled in the service layer before creating a Task object.
  - Type hints are mandatory for all attributes and methods.
- **TaskStorage Class**:
  - A singleton class to ensure a single instance manages the in-memory list of tasks.
  - Attributes: `tasks` (list), `next_id` (int)
  - Methods: `generate_id()`, `add()`, `get_all()`, `get_by_id()`, `update()`, `delete()`

### 2. SERVICES LAYER (`src/services/task_service.py`)
- **TaskService Class**:
  - Contains the core business logic of the application.
  - Dependencies: Injects the `TaskStorage` instance.
  - Methods: `create_task()`, `get_all_tasks()`, `get_task_by_id()`, `update_task()`, `delete_task()`, `toggle_task_status()`.
  - Handles validation logic and error handling, raising exceptions for issues like "Task not found" or invalid data.

### 3. VIEWS LAYER (`src/views/cli.py`)
- **CLI Class**:
  - Responsible for all user interaction.
  - Dependencies: Injects the `TaskService` instance.
  - Methods: `display_menu()`, `get_menu_choice()`, methods to handle each menu option (`handle_add_task`, etc.), `display_tasks()`, `get_input()`, `show_error()`, `show_success()`.
  - Manages the main application loop and user input/output.

### 4. MAIN APPLICATION (`src/main.py`)
- The entry point of the application.
- Initializes the `TaskStorage`, `TaskService`, and `CLI` classes.
- Runs the main loop of the `CLI` class.

## Key Methods & Signatures
- **Task**: `__init__(id: int, title: str, description: str = "", completed: bool = False)`
- **TaskStorage**: `add(task: Task)`, `get_by_id(task_id: int) -> Task | None`, `update(task_id: int, **kwargs) -> bool`
- **TaskService**: `create_task(title: str, description: str = "") -> Task`, `update_task(task_id: int, title: str | None, description: str | None) -> bool`
- **CLI**: `run()`, `display_menu()`, `get_menu_choice() -> int`

## TESTING APPROACH
- **Unit Testing**: Each layer will be tested independently. `TaskStorage` will be mocked when testing `TaskService`. `TaskService` will be mocked when testing the `CLI` view.
- **Manual Testing**: A suite of manual tests will be performed to ensure the end-to-end user flows are working as expected, covering all user journeys and error conditions defined in the spec.

## Dependencies
- **Required**: Python 3.13+
- **Development**: `uv` for environment management, `pytest` for testing.