# Feature Specification: Todo Console App - Phase I

**Feature Branch**: `001-todo-cli-crud`  
**Created**: 2025-12-28
**Status**: Draft  
**Input**: User description: "Phase I: Todo Console App - Requirements Specification..."

## PROJECT OVERVIEW
- **Purpose**: Command-line todo application for personal task management
- **Scope**: 5 Basic Level features only
- **Success Criteria**: All features work via CLI, code follows constitution

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add Task (Priority: P1)
A user can add a new task to their todo list.
**Independent Test**: Can be tested by running the "Add Task" command and verifying the task appears in the "View Tasks" list.
**Acceptance Scenarios**:
1. **Given** the user is at the main menu, **When** they select "Add Task", **Then** the system prompts for a title and description, creates a new task with a unique ID and "Pending" status, and confirms creation.
2. **Given** the user is adding a task, **When** they provide a title but no description, **Then** the task is created successfully with an empty description.

### User Story 2 - View Tasks (Priority: P1)
A user can view all the tasks in their todo list.
**Independent Test**: Can be tested by running the "View Tasks" command.
**Acceptance Scenarios**:
1. **Given** there are tasks in the list, **When** the user selects "View Tasks", **Then** the system displays all tasks formatted with ID, Title, Status, and Description, sorted by ID.
2. **Given** the task list is empty, **When** the user selects "View Tasks", **Then** the system displays "No tasks yet".

### User Story 3 - Update Task (Priority: P2)
A user can update the title and/or description of an existing task.
**Independent Test**: Can be tested by running "Update Task", changing a value, and verifying the change in the "View Tasks" list.
**Acceptance Scenarios**:
1. **Given** a task exists, **When** the user selects "Update Task" and enters the task's ID, **Then** they are prompted for a new title and description and the task is updated.
2. **Given** a user is updating a task, **When** they press Enter for the title or description prompt, **Then** the original value is kept.

### User Story 4 - Delete Task (Priority: P2)
A user can delete a task from their todo list.
**Independent Test**: Can be tested by running "Delete Task" and verifying the task is gone from the "View Tasks" list.
**Acceptance Scenarios**:
1. **Given** a task exists, **When** the user selects "Delete Task", enters the ID, and confirms, **Then** the task is removed from storage.

### User Story 5 - Toggle Task Status (Priority: P2)
A user can mark a task as complete or pending.
**Independent Test**: Can be tested by running "Toggle Task Status" and verifying the status change in the "View Tasks" list.
**Acceptance Scenarios**:
1. **Given** a task is "Pending", **When** the user toggles its status, **Then** the status becomes "Complete".
2. **Given** a task is "Complete", **When** the user toggles its status, **Then** the status becomes "Pending".

---
## Edge Cases
- **Invalid menu choice**: Show an error message and redisplay the menu.
- **Task not found**: Show a friendly error message when a user enters an invalid ID for updating, deleting, or toggling status.
- **Invalid input**: Show a validation error if the task title is too long or empty.
- **Non-numeric ID input**: Show an error and re-prompt if the user enters a non-numeric value for a task ID.

## Requirements *(mandatory)*

### Functional Requirements
- **FR-1: Task Creation**: System MUST accept a title (1-200 chars, required) and a description (0-1000 chars, optional), auto-generate a sequential integer ID, set status to "Pending", and store it in memory.
- **FR-2: Task Viewing**: System MUST display all tasks in a readable format (ID, title, status, description), handle an empty list gracefully, and sort tasks by ID.
- **FR-3: Task Updating**: System MUST find a task by ID, allow updating of its title and/or description, and validate new inputs.
- **FR-4: Task Deletion**: System MUST find a task by ID, ask for user confirmation, and remove the task from storage.
- **FR-5: Status Toggle**: System MUST find a task by ID and toggle its status between "Pending" and "Complete".

### Key Entities *(include if feature involves data)*
- **Task**: Represents a single todo item.
  - `id`: int (unique, sequential, starting from 1)
  - `title`: str (1-200 characters)
  - `description`: str (0-1000 characters)
  - `completed`: bool (True for "Complete", False for "Pending")

### Interface Requirements
- Main menu with 6 options: (1) Add, (2) View, (3) Update, (4) Delete, (5) Toggle Status, (6) Exit.
- Clear prompts and confirmations for all user interactions.
- Display clear error messages for invalid inputs.
- The screen should be cleared between major operations for better readability (optional).

### Domain Rules
- Task IDs must be unique and sequential.
- Task title cannot be empty and has a max length of 200 characters.
- Task description has a max length of 1000 characters.
- A new task always starts with a "Pending" status.
- Deleted tasks are not recoverable.

### Out of Scope (Phase I)
- Persistent storage (database/files).
- Web interface or any GUI.
- User authentication.
- Task priorities, tags, or due dates.
- Search and filtering functionality.
- Multi-user capabilities.

## Success Criteria *(mandatory)*
- **SC-001**: A user can successfully add, view, update, delete, and toggle the status of tasks via the CLI.
- **SC-002**: The application correctly handles all specified error conditions with clear user feedback.
- **SC-003**: The application exits cleanly without errors when the user chooses the exit option.
- **SC-004**: All code adheres to the principles outlined in the project constitution, including PEP 8 style, type hints, and separation of concerns.
