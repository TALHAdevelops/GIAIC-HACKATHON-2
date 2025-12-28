<!--
Sync Impact Report:
- Version change: 0.0.0 → 1.0.0
- Added sections:
  - I. Project Principles
  - II. Architecture Constraints
  - III. Technical Standards
  - IV. Development Constraints
  - V. Non-Negotiables
  - VI. Phase I Specifics
- Removed sections: None
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md
  - ✅ .specify/templates/spec-template.md
  - ✅ .specify/templates/tasks-template.md
  - ✅ README.md
-->
# Todo Console App Constitution

## Project Context
- **Command-line todo application**
- **Technology**: Python 3.13+ with UV package manager
- **Storage**: In-memory (Python data structures)
- **Features**: Add, Delete, Update, View, Mark Complete (5 Basic Level features)
- **Interface**: Console/CLI only

## Core Principles

### I. Project Principles
- **Code Quality**: Code must be clean, readable, and maintainable.
- **Python Best Practices**: Adherence to PEP 8 is mandatory. Type hints are required for all function signatures.
- **Testing**: All functions and methods must be designed to be testable. Unit tests are required for core logic.
- **Documentation**: All modules, classes, and functions must have clear and concise docstrings explaining their purpose, arguments, and return values.

### II. Architecture Constraints
- **Storage**: All application state must be managed in-memory using standard Python data structures. No file system or database persistence is allowed in Phase I.
- **Interface**: The application must expose a command-line interface (CLI) only.
- **Separation of Concerns**: The codebase must be organized with a clean separation between data models (the "what"), services (the "how"), and views (the "presentation").
- **Dependencies**: Minimize external dependencies. Any new dependency requires justification and team approval.

### III. Technical Standards
- **Python Version**: The project must use Python 3.13 or newer.
- **Package Management**: The `uv` package manager must be used for all dependency management.
- **Code Style**: Code must be formatted according to PEP 8. Linters and formatters should be used to enforce this.
- **Typing**: Mandatory use of type hints for all functions and methods.
- **Error Handling**: The application must handle potential errors gracefully and provide clear feedback to the user.
- **Input Validation**: All user input must be validated to prevent errors and ensure data integrity.

### IV. Development Constraints
- **No Web Frameworks**: The use of web frameworks (e.g., Flask, Django) is prohibited.
- **No Databases**: The use of any database system (SQL or NoSQL) is prohibited.
- **Console-Only**: The application must run exclusively in the console.
- **Testable Components**: All components must be designed and written to be independently testable.

### V. Non-Negotiables
- **Spec-Driven Development**: All development work must be guided by a specification. No feature shall be implemented without a corresponding approved spec.
- **Clean Separation of Concerns**: Strict adherence to the separation of models, services, and views.
- **Single Responsibility**: Every function and class should have a single, well-defined responsibility.
- **No Code Duplication**: Actively avoid code duplication through the use of functions, classes, and modules.

### VI. Phase I Specifics
- **Task Storage**: Tasks must be stored in a Python list or dictionary.
- **Task IDs**: Task IDs must be auto-generated integers.
- **User Interface**: The CLI should be a simple, menu-driven interface.
- **Data Persistence**: Data persistence is not required for Phase I. The application state will be ephemeral.

## Governance
All development must adhere to the principles outlined in this constitution. Any amendments require team consensus and must be documented by updating this file. All code reviews must validate compliance with these standards.

**Version**: 1.0.0 | **Ratified**: 2025-12-28 | **Last Amended**: 2025-12-28