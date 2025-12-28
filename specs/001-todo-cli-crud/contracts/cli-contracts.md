# CLI Contracts for Todo Console App

This document outlines the contracts for the Command-Line Interface, including menus, prompts, and message formats.

## Main Menu
The application must display the following menu as the main point of interaction:

```
===== TODO APP =====
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Exit
====================
Enter choice (1-6): 
```

## Task Display Format
When tasks are viewed, each task must be displayed in the following format:

```
ID: 1
Title: Buy groceries
Status: Pending
Description: Milk, eggs, bread
---
```
If the status is `True`, it should be displayed as "Complete".

## Input Prompts
The application must use the following prompts to get user input:

- **Add Task**:
  - `Enter task title: `
  - `Enter description (optional): `
- **Update/Delete/Toggle**:
  - `Enter task ID: `
- **Update Task**:
  - `Enter new title (or press Enter to keep current): `
  - `Enter new description (or press Enter to keep current): `

## Confirmation Messages

### Success Messages
- **Creation**: `✓ Task created successfully (ID: X)` where X is the new task ID.
- **Update**: `✓ Task updated successfully`
- **Deletion**: `✓ Task deleted successfully`
- **Toggle**: `✓ Task marked as [Complete/Pending]`

### Error Messages
- **Invalid Choice**: `✗ Error: Invalid choice. Please enter 1-6`
- **Not Found**: `✗ Error: Task not found`
- **Validation**:
  - `✗ Error: Title cannot be empty`
  - `✗ Error: Title too long (max 200 characters)`
- **Invalid Input Type**: `✗ Error: Invalid input. Please enter a valid number.`
