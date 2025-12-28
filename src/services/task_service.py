from src.models.task import Task, TaskStorage
from typing import Optional

class TaskService:
    def __init__(self, storage: TaskStorage):
        self.storage = storage

    def create_task(self, title: str, description: Optional[str] = None) -> Task:
        if not title or not (1 <= len(title) <= 200):
            raise ValueError("Title must be between 1 and 200 characters.")
        if description is None:
            description = ""
        if not (0 <= len(description) <= 1000):
            raise ValueError("Description must be between 0 and 1000 characters.")

        new_id = self.storage.generate_id()
        task = Task(id=new_id, title=title, description=description)
        self.storage.add(task)
        return task

    def get_all_tasks(self) -> list[Task]:
        return self.storage.get_all()

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        if title is not None and not (1 <= len(title) <= 200):
            raise ValueError("Title must be between 1 and 200 characters.")
        if description is not None and not (0 <= len(description) <= 1000):
            raise ValueError("Description must be between 0 and 1000 characters.")
        
        # Only update provided fields
        update_data = {}
        if title is not None:
            update_data['title'] = title
        if description is not None:
            update_data['description'] = description

        return self.storage.update(task_id, **update_data)

    def delete_task(self, task_id: int) -> bool:
        return self.storage.delete(task_id)

    def toggle_task_status(self, task_id: int) -> bool:
        task = self.storage.get_by_id(task_id)
        if task:
            task.completed = not task.completed
            return True
        return False
