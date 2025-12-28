from src.services.task_service import TaskService
from src.models.task import Task
from typing import Optional

class CLI:
    def __init__(self, service: TaskService):
        self.service = service

    def _get_input(self, prompt: str, required: bool = True, max_length: int = -1, current_value: Optional[str] = None) -> str:
        while True:
            display_prompt = prompt
            if current_value is not None:
                display_prompt = prompt.replace("(", f"(current: '{current_value}', ")

            user_input = input(display_prompt).strip()

            if not user_input and current_value is not None: # User pressed enter to keep current value
                return current_value
            
            if required and not user_input:
                self._show_error("Input cannot be empty.")
            elif max_length != -1 and len(user_input) > max_length:
                self._show_error(f"Input exceeds maximum length of {max_length} characters.")
            else:
                return user_input

    def _show_success(self, message: str) -> None:
        print(f"\033[92m✓ {message}\033[0m") # Green text

    def _show_error(self, message: str) -> None:
        print(f"\033[91m✗ Error: {message}\033[0m") # Red text

    def _display_tasks(self, tasks: list[Task]) -> None:
        if not tasks:
            print("No tasks yet.")
            return

        for task in tasks:
            status = "Complete" if task.completed else "Pending"
            print(f"\nID: {task.id}")
            print(f"Title: {task.title}")
            print(f"Status: {status}")
            print(f"Description: {task.description}")
            print("---")

    def handle_add_task(self) -> None:
        self._show_success("--- Add New Task ---")
        title = self._get_input("Enter task title: ", required=True, max_length=200)
        description = self._get_input("Enter description (optional): ", required=False, max_length=1000)

        try:
            task = self.service.create_task(title, description)
            self._show_success(f"Task created successfully (ID: {task.id})")
        except ValueError as e:
            self._show_error(str(e))

    def handle_view_tasks(self) -> None:
        self._show_success("--- Your Tasks ---")
        tasks = self.service.get_all_tasks()
        self._display_tasks(tasks)

    def handle_update_task(self) -> None:
        self._show_success("--- Update Task ---")
        tasks = self.service.get_all_tasks()
        self._display_tasks(tasks)

        if not tasks:
            return

        try:
            task_id_str = self._get_input("Enter task ID to update: ", required=True)
            task_id = int(task_id_str)
        except ValueError:
            self._show_error("Invalid task ID. Please enter a number.")
            return

        task_to_update = self.service.storage.get_by_id(task_id)
        if not task_to_update:
            self._show_error("Task not found.")
            return

        new_title = self._get_input(f"Enter new title (or press Enter to keep current: '{task_to_update.title}'): ", required=False, max_length=200, current_value=task_to_update.title)
        new_description = self._get_input(f"Enter new description (or press Enter to keep current: '{task_to_update.description}'): ", required=False, max_length=1000, current_value=task_to_update.description)

        update_data = {}
        if new_title != task_to_update.title: # Only update if changed
            update_data['title'] = new_title
        if new_description != task_to_update.description: # Only update if changed
            update_data['description'] = new_description

        if not update_data:
            self._show_success("No changes provided. Task not updated.")
            return

        try:
            success = self.service.update_task(task_id, **update_data)
            if success:
                self._show_success("Task updated successfully.")
            else:
                self._show_error("Task not found or no changes made.") # Should not happen if task_to_update exists
        except ValueError as e:
            self._show_error(str(e))

    def handle_delete_task(self) -> None:
        self._show_success("--- Delete Task ---")
        tasks = self.service.get_all_tasks()
        self._display_tasks(tasks)

        if not tasks:
            return

        try:
            task_id_str = self._get_input("Enter task ID to delete: ", required=True)
            task_id = int(task_id_str)
        except ValueError:
            self._show_error("Invalid task ID. Please enter a number.")
            return

        confirmation = self._get_input(f"Are you sure you want to delete task ID {task_id}? (yes/no): ", required=True).lower()
        if confirmation != 'yes':
            self._show_success("Task deletion cancelled.")
            return

        deleted = self.service.delete_task(task_id)
        if deleted:
            self._show_success("Task deleted successfully.")
        else:
            self._show_error("Task not found.")

    def handle_toggle_status(self) -> None:
        self._show_success("--- Toggle Task Status ---")
        tasks = self.service.get_all_tasks()
        self._display_tasks(tasks)

        if not tasks:
            return

        try:
            task_id_str = self._get_input("Enter task ID to toggle status: ", required=True)
            task_id = int(task_id_str)
        except ValueError:
            self._show_error("Invalid task ID. Please enter a number.")
            return
        
        task_to_toggle = self.service.storage.get_by_id(task_id)
        if not task_to_toggle:
            self._show_error("Task not found.")
            return

        toggled = self.service.toggle_task_status(task_id)
        if toggled:
            new_status = "Complete" if task_to_toggle.completed else "Pending"
            self._show_success(f"Task marked as {new_status}.")
        else:
            self._show_error("Task not found or status could not be toggled.")

    def display_menu(self) -> None:
        print("""
===== TODO APP =====
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Exit
====================
""")

    def get_menu_choice(self) -> int:
        while True:
            try:
                choice_str = self._get_input("Enter choice (1-6): ", required=True)
                choice = int(choice_str)
                if 1 <= choice <= 6:
                    return choice
                else:
                    self._show_error("Invalid choice. Please enter a number between 1 and 6.")
            except ValueError:
                self._show_error("Invalid input. Please enter a number.")
