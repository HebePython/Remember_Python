"""
Integration tests that test multiple components together.
"""

import pytest
from myapp.models import Task, TaskManager, Priority, TaskStatus
from myapp.utils import ConfigManager


@pytest.mark.integration
class TestTaskManagerIntegration:
    """Integration tests for task management workflow."""
    
    def test_complete_task_workflow(self, task_manager):
        """Test a complete workflow from creation to completion."""
        # Create task
        task = Task(
            title="Integration test task",
            description="Testing the full workflow",
            priority=Priority.HIGH
        )
        task.add_tag("test")
        task.add_tag("integration")
        
        # Add to manager
        task_id = task_manager.add_task(task)
        assert task_manager.get_task_count() == 1
        
        # Mark in progress
        task.mark_in_progress()
        in_progress = task_manager.get_tasks_by_status(TaskStatus.IN_PROGRESS)
        assert len(in_progress) == 1
        
        # Complete task
        task.mark_complete()
        completed = task_manager.get_tasks_by_status(TaskStatus.DONE)
        assert len(completed) == 1
        
        # Search for task
        results = task_manager.search_tasks("integration")
        assert len(results) == 1
        assert results[0] is task
        
        # Clear completed
        cleared = task_manager.clear_completed()
        assert cleared == 1
        assert task_manager.get_task_count() == 0
    
    def test_multiple_tasks_workflow(self, task_manager):
        """Test managing multiple tasks with different states."""
        # Create multiple tasks
        tasks = [
            Task(title=f"Task {i}", priority=Priority.MEDIUM)
            for i in range(5)
        ]
        
        # Add all tasks
        for task in tasks:
            task_manager.add_task(task)
        
        assert task_manager.get_task_count() == 5
        
        # Complete some tasks
        tasks[0].mark_complete()
        tasks[2].mark_complete()
        tasks[4].mark_complete()
        
        assert task_manager.get_completed_count() == 3
        
        # Get only pending tasks
        pending = task_manager.get_tasks_by_status(TaskStatus.TODO)
        assert len(pending) == 2
        
        # Clear completed
        task_manager.clear_completed()
        assert task_manager.get_task_count() == 2
