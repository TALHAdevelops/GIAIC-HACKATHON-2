# Data Model for Todo Console App

## Task Entity
This document defines the structure of the `Task` entity, which is the core data object in the application.

### Schema
The `Task` object has the following attributes:

| Attribute     | Type    | Description                                     | Constraints            |
|---------------|---------|-------------------------------------------------|------------------------|
| `id`          | `int`   | A unique identifier for the task.               | Required, Auto-generated |
| `title`       | `str`   | A short, descriptive title for the task.        | Required, 1-200 chars  |
| `description` | `str`   | A more detailed description of the task.        | Optional, 0-1000 chars |
| `completed`   | `bool`  | The completion status of the task.              | Required, Default: `False` |

### Example Object
```json
{
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "completed": false
}
```

### Storage
- The tasks will be stored in an in-memory Python list of `Task` objects: `tasks: list[Task] = []`.
- A separate integer variable, `next_id: int = 1`, will be maintained to generate unique task IDs.
- All data is ephemeral and will be lost when the application closes.
