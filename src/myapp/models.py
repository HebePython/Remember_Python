"""
Domain models for the application.
Demonstrates OOP principles: encapsulation, validation, and business logic.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional
from enum import Enum


class Priority(Enum):
    """Task priority levels."""
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    URGENT = 4


class TaskStatus(Enum):
    """Task status options."""
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"
    CANCELLED = "cancelled"


@dataclass
class Task:
    """
    Represents a task in the system.
    
    Demonstrates:
    - Dataclasses for cleaner code
    - Type hints
    - Validation
    - Default values
    """
    title: str
    description: str = ""
    priority: Priority = Priority.MEDIUM
    status: TaskStatus = TaskStatus.TODO
    created_at: datetime = field(default_factory=datetime.now)
    completed_at: Optional[datetime] = None
    tags: List[str] = field(default_factory=list)
    
    def __post_init__(self):
        """Validate task data after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")
        
        if len(self.title) > 200:
            raise ValueError("Task title too long (max 200 characters)")
    
    def mark_complete(self) -> None:
        """Mark the task as completed."""
        if self.status == TaskStatus.DONE:
            raise ValueError("Task is already completed")
        
        self.status = TaskStatus.DONE
        self.completed_at = datetime.now()
    
    def mark_in_progress(self) -> None:
        """Mark the task as in progress."""
        if self.status == TaskStatus.DONE:
            raise ValueError("Cannot change status of completed task")
        
        self.status = TaskStatus.IN_PROGRESS
    
    def add_tag(self, tag: str) -> None:
        """Add a tag to the task."""
        tag = tag.strip().lower()
        if tag and tag not in self.tags:
            self.tags.append(tag)
    
    def remove_tag(self, tag: str) -> None:
        """Remove a tag from the task."""
        tag = tag.strip().lower()
        if tag in self.tags:
            self.tags.remove(tag)
    
    def is_overdue(self, due_date: Optional[datetime] = None) -> bool:
        """Check if task is overdue based on a due date."""
        if due_date is None or self.status == TaskStatus.DONE:
            return False
        return datetime.now() > due_date


class TaskManager:
    """
    Manages a collection of tasks.
    
    Demonstrates:
    - Class-based state management
    - CRUD operations
    - Filtering and searching
    """
    
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id = 1
        self._task_ids: dict[int, Task] = {}
    
    def add_task(self, task: Task) -> int:
        """Add a task and return its ID."""
        task_id = self._next_id
        self._tasks.append(task)
        self._task_ids[task_id] = task
        self._next_id += 1
        return task_id
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by ID."""
        return self._task_ids.get(task_id)
    
    def remove_task(self, task_id: int) -> bool:
        """Remove a task by ID. Returns True if successful."""
        task = self._task_ids.get(task_id)
        if task:
            self._tasks.remove(task)
            del self._task_ids[task_id]
            return True
        return False
    
    def get_all_tasks(self) -> List[Task]:
        """Get all tasks."""
        return self._tasks.copy()
    
    def get_tasks_by_status(self, status: TaskStatus) -> List[Task]:
        """Get all tasks with a specific status."""
        return [task for task in self._tasks if task.status == status]
    
    def get_tasks_by_priority(self, priority: Priority) -> List[Task]:
        """Get all tasks with a specific priority."""
        return [task for task in self._tasks if task.priority == priority]
    
    def search_tasks(self, query: str) -> List[Task]:
        """Search tasks by title or description."""
        query = query.lower()
        return [
            task for task in self._tasks
            if query in task.title.lower() or query in task.description.lower()
        ]
    
    def get_task_count(self) -> int:
        """Get total number of tasks."""
        return len(self._tasks)
    
    def get_completed_count(self) -> int:
        """Get number of completed tasks."""
        return len(self.get_tasks_by_status(TaskStatus.DONE))
    
    def clear_completed(self) -> int:
        """Remove all completed tasks. Returns count of removed tasks."""
        completed = self.get_tasks_by_status(TaskStatus.DONE)
        count = 0
        for task in completed:
            for task_id, t in list(self._task_ids.items()):
                if t is task:
                    self.remove_task(task_id)
                    count += 1
                    break
        return count
