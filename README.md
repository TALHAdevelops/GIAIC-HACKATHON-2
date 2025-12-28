# Todo Console App

A simple, command-line todo application for personal task management, built in Python.

This project is managed using Spec-Driven Development, ensuring a structured and principled approach to development. All foundational principles and standards are meticulously defined in the [Project Constitution](.specify/memory/constitution.md).

## Table of Contents
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Spec-Driven Development](#spec-driven-development)
- [Further Documentation](#further-documentation)

## Features
The application provides 5 basic task management features:
1.  **Add Task**: Create a new task with a title and optional description.
2.  **View All Tasks**: Display a list of all tasks with their ID, title, status (Pending/Complete), and description.
3.  **Update Task**: Modify the title and/or description of an existing task by its ID.
4.  **Delete Task**: Remove a task by its ID, with a confirmation step.
5.  **Toggle Task Status**: Change a task's status between "Pending" and "Complete".

## Prerequisites
-   **Python 3.13 or newer**: The application is developed with Python 3.13+.
-   **`uv` package manager**: Used for managing Python dependencies and virtual environments.

## Installation
1.  **Clone the repository**:
    ```bash
    git clone <repository_url>
    cd todo-console-app # Replace with actual directory name if different
    ```
    (Note: If this is not a git repository, you would just be in the project directory.)

2.  **Create a virtual environment** using `uv`:
    ```bash
    uv venv
    ```

3.  **Activate the virtual environment**:
    -   On Windows:
        ```bash
        .venv\Scripts\activate
        ```
    -   On macOS/Linux:
        ```bash
        source .venv/bin/activate
        ```

4.  **Install dependencies**:
    Currently, there are no external Python dependencies beyond the standard library for Phase I. If `requirements.txt` is created later, you would install with:
    ```bash
    uv pip install -r requirements.txt
    ```

## Usage
To start the application, first ensure your virtual environment is activated.

The recommended way to run the application is as a Python module:
```bash
python -m src.main
```
This ensures Python correctly recognizes the project structure and resolves internal imports.

Alternatively, if you are using `uv` to manage your project execution, you can use:
```bash
uv run python src/main.py
```

If you are running this application within an integrated development environment (IDE) or a specialized CLI tool that captures process output (like this one), you might need to focus into the terminal (e.g., by pressing `Ctrl + F`) to interact with the application's menu.

You will be presented with a main menu. Follow the on-screen prompts to manage your tasks.

## Project Structure
The project follows a clean, layered architecture:
```
src/
├── __init__.py
├── models/                  # Data models (Task, TaskStorage)
│   ├── __init__.py
│   └── task.py
├── services/                # Business logic (TaskService)
│   ├── __init__.py
│   └── task_service.py
├── views/                   # User interface (CLI)
│   ├── __init__.py
│   └── cli.py
└── main.py                  # Application entry point
```

## Spec-Driven Development
This project adheres to a Spec-Driven Development (SDD) methodology. All features are first specified, planned, and then broken down into atomic tasks before implementation begins. This ensures clarity, consistency, and traceability throughout the development lifecycle.

## Further Documentation
-   **Project Constitution**: Defines core principles, architectural constraints, and technical standards.
    [.specify/memory/constitution.md](.specify/memory/constitution.md)
-   **Feature Specification**: Details user stories, functional requirements, and success criteria for the app.
    [specs/001-todo-cli-crud/spec.md](specs/001-todo-cli-crud/spec.md)
-   **Implementation Plan**: Outlines the technical architecture and component breakdown.
    [specs/001-todo-cli-crud/plan.md](specs/001-todo-cli-crud/plan.md)
-   **Task Breakdown**: A comprehensive list of atomic implementation tasks.
    [specs/001-todo-cli-crud/tasks.md](specs/001-todo-cli-crud/tasks.md)
-   **Data Model**: Detailed structure of the `Task` entity.
    [specs/001-todo-cli-crud/data-model.md](specs/001-todo-cli-crud/data-model.md)
-   **CLI Contracts**: Defines the interface design for the command-line application.
    [specs/001-todo-cli-crud/contracts/cli-contracts.md](specs/001-todo-cli-crud/contracts/cli-contracts.md)
-   **Quickstart Guide**: Instructions to get the application up and running quickly.
    [specs/001-todo-cli-crud/quickstart.md](specs/001-todo-cli-crud/quickstart.md)