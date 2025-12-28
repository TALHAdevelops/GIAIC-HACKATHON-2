# Tasks: Todo Console App - Phase I

**Input**: Design documents from `specs/001-todo-cli-crud/`
**Prerequisites**: plan.md, spec.md, data-model.md

## Format: `[ID] [P?] [Story] Description`
- **[P]**: Can run in parallel
- **[Story]**: User story (US1, US2, etc.)

---
## Phase 1: Setup (Shared Infrastructure)
**Purpose**: Initialize the project structure and configuration.
- [x] T001 Create `pyproject.toml` and configure for Python 3.13+ with `uv`.
- [x] T002 [P] Create directory structure `src/models`, `src/services`, `src/views`.
- [x] T003 [P] Add `__init__.py` to `src`, `src/models`, `src/services`, and `src/views`.

---
## Phase 2: Foundational (Blocking Prerequisites)
**Purpose**: Implement the core data model and class skeletons that all features depend on.
**⚠️ CRITICAL**: User story work cannot begin until this phase is complete.

- [x] T004 Create `Task` dataclass in `src/models/task.py`.
- [x] T005 Create `TaskStorage` singleton class in `src/models/task.py`.
- [x] T006 [P] Create `TaskService` class skeleton in `src/services/task_service.py`.
- [x] T007 [P] Create `CLI` class skeleton in `src/views/cli.py`.
- [x] T008 Create application entry point in `src/main.py` with a placeholder main loop.

**Checkpoint**: Foundation is ready. User story implementation can begin.

---
## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP
**Goal**: Allow a user to add a new task.
**Independent Test**: Run the app, add a task, and see it appear when viewing tasks (once US2 is done).

### Implementation for User Story 1
- [x] T009 [US1] Implement the `create_task` method in `src/services/task_service.py`.
- [x] T010 [US1] Implement the `handle_add_task` method in `src/views/cli.py`.

**Checkpoint**: Users can add new tasks. This completes the MVP core functionality.

---
## Phase 4: User Story 2 - View Tasks (Priority: P1)
**Goal**: Allow a user to view all tasks.
**Independent Test**: Run the app, add a task, and run the view command to see it listed.

### Implementation for User Story 2
- [x] T011 [US2] Implement the `get_all_tasks` method in `src/services/task_service.py`.
- [x] T012 [US2] Implement the `handle_view_tasks` method in `src/views/cli.py`.
- [x] T013 [US2] Implement the `display_tasks` helper method in `src/views/cli.py`.

**Checkpoint**: Users can view all their tasks.

---
## Phase 5: User Story 3 - Update Task (Priority: P2)
**Goal**: Allow a user to update an existing task.
**Independent Test**: Add a task, update it, and view it to confirm the changes.

### Implementation for User Story 3
- [x] T014 [US3] Implement the `update_task` method in `src/services/task_service.py`.
- [x] T015 [US3] Implement the `handle_update_task` method in `src/views/cli.py`.

---
## Phase 6: User Story 4 - Delete Task (Priority: P2)
**Goal**: Allow a user to delete a task.
**Independent Test**: Add a task, delete it, and view the list to confirm it's gone.

### Implementation for User Story 4
- [x] T016 [US4] Implement the `delete_task` method in `src/services/task_service.py`.
- [x] T017 [US4] Implement the `handle_delete_task` method in `src/views/cli.py`.

---
## Phase 7: User Story 5 - Toggle Task Status (Priority: P2)
**Goal**: Allow a user to mark a task as complete or pending.
**Independent Test**: Add a task, toggle its status, and view it to confirm the change.

### Implementation for User Story 5
- [x] T018 [US5] Implement the `toggle_task_status` method in `src/services/task_service.py`.
- [x] T019 [US5] Implement the `handle_toggle_status` method in `src/views/cli.py`.

---
## Phase 8: Polish & Cross-Cutting Concerns
**Purpose**: Finalize the application's UI, error handling, and documentation.

- [x] T020 [P] Implement `display_menu` and `get_menu_choice` in `src/views/cli.py`.
- [x] T021 [P] Implement `show_error`, `show_success`, and `get_input` helpers in `src/views/cli.py`.
- [x] T022 Finalize the main application loop in `src/main.py` to correctly route user choices.
- [x] T023 Add comprehensive error handling (try-except blocks, validation checks) in `src/main.py` and `src/views/cli.py`.
- [x] T024 [P] Create a comprehensive `README.md` with setup and usage instructions.
- [x] T025 [P] Create `AGENT.md` with notes on the development process.
- [ ] T026 Perform full manual testing of all features and edge cases.

---
## Dependencies & Execution Order
- **Phase 1 (Setup)** must be completed first.
- **Phase 2 (Foundational)** depends on Phase 1 and blocks all user stories.
- **User Stories (Phases 3-7)** can be implemented after Phase 2. While they can be implemented in parallel by different developers, a sequential approach is recommended for a single developer, following priority (P1 then P2).
  - US1 and US2 should be done first to establish a baseline `add -> view` loop.
- **Phase 8 (Polish)** depends on all user story implementations.
