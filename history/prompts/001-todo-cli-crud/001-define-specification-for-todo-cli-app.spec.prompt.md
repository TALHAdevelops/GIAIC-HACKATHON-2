---
id: 001
title: Define Specification for Todo CLI App
stage: spec
date: 2025-12-28
surface: agent
model: gemini-pro
feature: 001-todo-cli-crud
branch: 001-todo-cli-crud
user: user
command: /sp.specify
labels: ["spec", "todo-app"]
links:
  spec: specs/001-todo-cli-crud/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-todo-cli-crud/spec.md
 - specs/001-todo-cli-crud/checklists/requirements.md
tests:
 - none
---

## Prompt

Phase I: Todo Console App - Requirements Specification Based on sp.constitution, define WHAT we're building. PROJECT OVERVIEW - Purpose: Command-line todo application for personal task management - Scope: 5 Basic Level features only - Success Criteria: All features work via CLI, code follows constitution USER JOURNEYS 1. Add Task Journey - User launches app and selects "Add Task" - System prompts for task title (required) - System prompts for task description (optional) - System generates unique task ID - System confirms task created with ID - User returns to main menu 2. View Tasks Journey - User selects "View Tasks" - System displays all tasks in formatted list - Each task shows: ID, Title, Status (Pending/Complete), Description - Empty list shows "No tasks yet" - User returns to main menu 3. Update Task Journey - User selects "Update Task" - System shows list of tasks - User enters task ID to update - System prompts for new title (press Enter to keep current) - System prompts for new description (press Enter to keep current) - System confirms update - User returns to main menu 4. Delete Task Journey - User selects "Delete Task" - System shows list of tasks - User enters task ID to delete - System asks for confirmation - System deletes task and confirms - User returns to main menu 5. Mark Complete/Incomplete Journey - User selects "Toggle Task Status" - System shows list of tasks - User enters task ID - System toggles status (Pending ↔ Complete) - System confirms new status - User returns to main menu FUNCTIONAL REQUIREMENTS FR-1: Task Creation - Accept title (1-200 characters, required) - Accept description (0-1000 characters, optional) - Auto-generate sequential integer ID - Set initial status to "Pending" - Store in memory FR-2: Task Viewing - Display all tasks in readable format - Show task ID, title, status, description - Handle empty task list gracefully - Sort by ID (ascending) FR-3: Task Updating - Find task by ID - Update title and/or description - Preserve task ID and original creation data - Validate new inputs same as creation FR-4: Task Deletion - Find task by ID - Remove from storage - Confirm before deletion - Handle invalid IDs gracefully FR-5: Status Toggle - Find task by ID - Toggle between Pending and Complete - Persist change in memory - Display updated status DATA REQUIREMENTS - Task structure: {id: int, title: str, description: str, completed: bool} - Storage: Python list or dictionary - ID generation: Sequential integers starting from 1 INTERFACE REQUIREMENTS - Main menu with 6 options: (1) Add, (2) View, (3) Update, (4) Delete, (5) Toggle Status, (6) Exit - Clear screen between operations (optional) - Display prompts and confirmations - Show error messages for invalid inputs ERROR HANDLING REQUIREMENTS - Invalid menu choice: show error, redisplay menu - Task not found: show friendly error message - Invalid title length: show validation error - Empty title: show error and re-prompt - Non-numeric ID input: show error and re-prompt ACCEPTANCE CRITERIA AC-1: Can add task with title only AC-2: Can add task with title and description AC-3: Can view all tasks with correct formatting AC-4: Can update task title AC-5: Can update task description AC-6: Can update both title and description AC-7: Can delete task by ID AC-8: Can mark task as complete AC-9: Can mark task as incomplete AC-10: App handles invalid inputs gracefully AC-11: App exits cleanly when user chooses exit DOMAIN RULES - Task IDs are unique and sequential - Title cannot be empty - Title max 200 characters - Description max 1000 characters - New tasks always start as "Pending" - Deleted tasks cannot be recovered OUT OF SCOPE (Phase I) - Persistent storage (database/files) - Web interface - User authentication - Task priorities or tags - Due dates - Search and filter - Multiple users

## Response snapshot

I have created the feature specification for the 'Todo Console App - Phase I'. The specification is located at `specs/001-todo-cli-crud/spec.md`. I have also created a quality checklist which has passed. The project is ready for the planning phase.

## Outcome

- ✅ Impact: High - Created a detailed specification for the core feature.
- 🧪 Tests: Not applicable for this task.
- 📁 Files: 2 files created.
- 🔁 Next prompts: /sp.plan
- 🧠 Reflection: The detailed user prompt made creating the specification straightforward.

## Evaluation notes (flywheel)

- Failure modes observed: The `create-new-feature.ps1` script failed, requiring a manual workaround.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
