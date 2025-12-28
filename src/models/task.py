from dataclasses import dataclass, field
from typing import Any

@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    completed: bool = False

    def __post_init__(self):
        if not (1 <= len(self.title) <= 200):
            raise ValueError("Title must be between 1 and 200 characters.")
        if not (0 <= len(self.description) <= 1000):
            raise ValueError("Description must be between 0 and 1000 characters.")

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
        }

    def __repr__(self) -> str:
        status = "Complete" if self.completed else "Pending"
        return f"ID: {self.id}\nTitle: {self.title}\nStatus: {status}\nDescription: {self.description}"


class TaskStorage:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(TaskStorage, cls).__new__(cls)
            cls._instance.tasks: list[Task] = []
            cls._instance.next_id: int = 1
        return cls._instance

    def generate_id(self) -> int:
        current_id = self.next_id
        self.next_id += 1
        return current_id

    def add(self, task: Task) -> None:
        self.tasks.append(task)

    def get_all(self) -> list[Task]:
        return sorted(self.tasks, key=lambda t: t.id)

    def get_by_id(self, task_id: int) -> Task | None:
        return next((task for task in self.tasks if task.id == task_id), None)

    def update(self, task_id: int, **kwargs) -> bool:
        task = self.get_by_id(task_id)
        if task:
            for key, value in kwargs.items():
                if hasattr(task, key):
                    setattr(task, key, value)
            return True
        return False

    def delete(self, task_id: int) -> bool:
        initial_len = len(self.tasks)
        self.tasks = [task for task in self.tasks if task.id != task_id]
        return len(self.tasks) < initial_len