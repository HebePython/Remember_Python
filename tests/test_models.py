"""
Unit tests for models module.

Demonstrates:
- Basic test structure
- Using fixtures
- Parametrized tests
- Testing exceptions
- Test markers
"""

import pytest
from datetime import datetime, timedelta
from myapp.models import Task, TaskManager, Priority, TaskStatus


class TestTask:
    """Test cases for the Task model."""
    
    def test_task_creation(self, sample_task):
        """Test basic task creation."""
        assert sample_task.title == "Sample Task"
        assert sample_task.priority == Priority.MEDIUM
        assert sample_task.status == TaskStatus.TODO
        assert sample_task.completed_at is None
    
    def test_task_validation_empty_title(self):
        """Test that empty titles are rejected."""
        with pytest.raises(ValueError, match="title cannot be empty"):
            Task(title="")
    
    def test_task_validation_long_title(self):
        """Test that overly long titles are rejected."""
        long_title = "x" * 201
        with pytest.raises(ValueError, match="too long"):
            Task(title=long_title)
    
    def test_mark_complete(self, sample_task):
        """Test marking a task as complete."""
        assert sample_task.status != TaskStatus.DONE
        assert sample_task.completed_at is None
        
        sample_task.mark_complete()
        
        assert sample_task.status == TaskStatus.DONE
        assert sample_task.completed_at is not None
        assert isinstance(sample_task.completed_at, datetime)
    
    def test_mark_complete_twice_raises_error(self, sample_task):
        """Test that completing a completed task raises an error."""
        sample_task.mark_complete()
        
        with pytest.raises(ValueError, match="already completed"):
            sample_task.mark_complete()
    
    def test_mark_in_progress(self, sample_task):
        """Test marking a task as in progress."""
        sample_task.mark_in_progress()
        assert sample_task.status == TaskStatus.IN_PROGRESS
    
    def test_cannot_change_completed_task_status(self, sample_task):
        """Test that completed tasks cannot be changed to in progress."""
        sample_task.mark_complete()
        
        with pytest.raises(ValueError, match="completed task"):
            sample_task.mark_in_progress()
    
    @pytest.mark.parametrize("tag,expected", [
        ("work", ["work"]),
        ("WORK", ["work"]),  # Should be lowercased
        ("  work  ", ["work"]),  # Should be trimmed
    ])
    def test_add_tag(self, sample_task, tag, expected):
        """Test adding tags with various formats."""
        sample_task.add_tag(tag)
        assert sample_task.tags == expected
    
    def test_add_duplicate_tag(self, sample_task):
        """Test that duplicate tags are not added."""
        sample_task.add_tag("work")
        sample_task.add_tag("work")
        assert sample_task.tags == ["work"]
    
    def test_remove_tag(self, sample_task):
        """Test removing a tag."""
        sample_task.add_tag("work")
        sample_task.add_tag("urgent")
        
        sample_task.remove_tag("work")
        
        assert sample_task.tags == ["urgent"]
    
    def test_is_overdue(self, sample_task):
        """Test overdue detection."""
        past_date = datetime.now() - timedelta(days=1)
        future_date = datetime.now() + timedelta(days=1)
        
        assert sample_task.is_overdue(past_date) is True
        assert sample_task.is_overdue(future_date) is False
        assert sample_task.is_overdue(None) is False
    
    def test_completed_task_not_overdue(self, sample_task):
        """Test that completed tasks are never overdue."""
        sample_task.mark_complete()
        past_date = datetime.now() - timedelta(days=1)
        
        assert sample_task.is_overdue(past_date) is False


class TestTaskManager:
    """Test cases for the TaskManager class."""
    
    def test_add_task(self, task_manager, sample_task):
        """Test adding a task returns an ID."""
        task_id = task_manager.add_task(sample_task)
        
        assert isinstance(task_id, int)
        assert task_id > 0
        assert task_manager.get_task_count() == 1
    
    def test_get_task(self, task_manager, sample_task):
        """Test retrieving a task by ID."""
        task_id = task_manager.add_task(sample_task)
        retrieved = task_manager.get_task(task_id)
        
        assert retrieved is sample_task
    
    def test_get_nonexistent_task(self, task_manager):
        """Test retrieving a nonexistent task returns None."""
        assert task_manager.get_task(999) is None
    
    def test_remove_task(self, task_manager, sample_task):
        """Test removing a task."""
        task_id = task_manager.add_task(sample_task)
        
        assert task_manager.remove_task(task_id) is True
        assert task_manager.get_task_count() == 0
        assert task_manager.get_task(task_id) is None
    
    def test_remove_nonexistent_task(self, task_manager):
        """Test removing a nonexistent task returns False."""
        assert task_manager.remove_task(999) is False
    
    def test_get_all_tasks(self, task_manager_with_tasks):
        """Test getting all tasks."""
        tasks = task_manager_with_tasks.get_all_tasks()
        assert len(tasks) == 3
    
    def test_get_all_tasks_returns_copy(self, task_manager, sample_task):
        """Test that get_all_tasks returns a copy, not the original list."""
        task_manager.add_task(sample_task)
        tasks1 = task_manager.get_all_tasks()
        tasks2 = task_manager.get_all_tasks()
        
        assert tasks1 is not tasks2  # Different list objects
        assert tasks1 == tasks2  # But same content
    
    def test_get_tasks_by_status(self, task_manager_with_tasks):
        """Test filtering tasks by status."""
        completed = task_manager_with_tasks.get_tasks_by_status(TaskStatus.DONE)
        todo = task_manager_with_tasks.get_tasks_by_status(TaskStatus.TODO)
        
        assert len(completed) == 1
        assert len(todo) == 2
    
    def test_get_tasks_by_priority(self, task_manager_with_tasks):
        """Test filtering tasks by priority."""
        high_priority = task_manager_with_tasks.get_tasks_by_priority(Priority.HIGH)
        
        assert len(high_priority) == 1
        assert high_priority[0].priority == Priority.HIGH
    
    @pytest.mark.parametrize("query,expected_count", [
        ("Sample", 1),
        ("Task", 3),  # All tasks have "Task" in title
        ("urgent", 1),
        ("nonexistent", 0),
    ])
    def test_search_tasks(self, task_manager_with_tasks, query, expected_count):
        """Test searching tasks with various queries."""
        results = task_manager_with_tasks.search_tasks(query)
        assert len(results) == expected_count
    
    def test_get_completed_count(self, task_manager_with_tasks):
        """Test getting count of completed tasks."""
        assert task_manager_with_tasks.get_completed_count() == 1
    
    def test_clear_completed(self, task_manager_with_tasks):
        """Test clearing all completed tasks."""
        initial_count = task_manager_with_tasks.get_task_count()
        cleared = task_manager_with_tasks.clear_completed()
        
        assert cleared == 1
        assert task_manager_with_tasks.get_task_count() == initial_count - 1
        assert task_manager_with_tasks.get_completed_count() == 0


@pytest.mark.slow
class TestTaskManagerPerformance:
    """Performance tests for TaskManager (marked as slow)."""
    
    def test_many_tasks(self, task_manager):
        """Test handling a large number of tasks."""
        # Add 1000 tasks
        for i in range(1000):
            task = Task(title=f"Task {i}", priority=Priority.LOW)
            task_manager.add_task(task)
        
        assert task_manager.get_task_count() == 1000
        
        # Search should still be fast
        results = task_manager.search_tasks("Task 5")
        assert len(results) > 0
