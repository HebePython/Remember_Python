"""
Pytest configuration and shared fixtures.

Fixtures are reusable test components that can be injected into test functions.
They help reduce code duplication and improve test organization.
"""

import pytest
from datetime import datetime
from myapp.models import Task, TaskManager, Priority, TaskStatus


@pytest.fixture
def sample_task():
    """
    Provides a sample task for testing.
    
    This fixture is function-scoped (default), meaning a new task
    is created for each test function that uses it.
    """
    return Task(
        title="Sample Task",
        description="This is a test task",
        priority=Priority.MEDIUM
    )


@pytest.fixture
def high_priority_task():
    """Provides a high-priority task."""
    return Task(
        title="Urgent Task",
        description="This needs immediate attention",
        priority=Priority.HIGH
    )


@pytest.fixture
def task_manager():
    """
    Provides a fresh TaskManager instance for each test.
    
    This ensures tests are isolated and don't affect each other.
    """
    return TaskManager()


@pytest.fixture
def task_manager_with_tasks(task_manager, sample_task, high_priority_task):
    """
    Provides a TaskManager pre-populated with tasks.
    
    This demonstrates fixture composition - using other fixtures
    to build more complex test scenarios.
    """
    task_manager.add_task(sample_task)
    task_manager.add_task(high_priority_task)
    
    # Add a completed task
    completed_task = Task(
        title="Completed Task",
        priority=Priority.LOW
    )
    completed_task.mark_complete()
    task_manager.add_task(completed_task)
    
    return task_manager


@pytest.fixture
def mock_datetime(monkeypatch):
    """
    Provides a way to mock datetime.now() for time-dependent tests.
    
    Usage in tests:
        def test_something(mock_datetime):
            fixed_time = datetime(2024, 1, 1, 12, 0, 0)
            mock_datetime(fixed_time)
            # Now datetime.now() returns fixed_time
    """
    def _mock_datetime(mock_now):
        class MockDateTime:
            @staticmethod
            def now():
                return mock_now
        
        monkeypatch.setattr("myapp.models.datetime", MockDateTime)
    
    return _mock_datetime
