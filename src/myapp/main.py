"""
Main application entry point.
"""

from myapp.models import Task, TaskManager, Priority, TaskStatus


def main():
    """
    Main application function.
    Demonstrates basic usage of the models.
    """
    print("🚀 MyApp Task Manager")
    print("-" * 40)
    
    # Create task manager
    manager = TaskManager()
    
    # Add some tasks
    task1 = Task(
        title="Learn Python testing with pytest",
        description="Master pytest, fixtures, and parallel testing",
        priority=Priority.HIGH
    )
    task1.add_tag("learning")
    task1.add_tag("python")
    
    task2 = Task(
        title="Build a medium-level project",
        description="Create a real application with proper structure",
        priority=Priority.URGENT
    )
    task2.add_tag("project")
    
    task3 = Task(
        title="Write clean, testable code",
        priority=Priority.MEDIUM
    )
    
    # Add tasks to manager
    id1 = manager.add_task(task1)
    id2 = manager.add_task(task2)
    id3 = manager.add_task(task3)
    
    print(f"✅ Added {manager.get_task_count()} tasks\n")
    
    # Display tasks
    print("📋 All Tasks:")
    for i, task in enumerate(manager.get_all_tasks(), 1):
        status_icon = "✓" if task.status == TaskStatus.DONE else "○"
        print(f"  {status_icon} {task.title}")
        print(f"    Priority: {task.priority.name}")
        if task.tags:
            print(f"    Tags: {', '.join(task.tags)}")
    
    # Mark a task as complete
    print(f"\n🎯 Completing task: {task1.title}")
    task1.mark_complete()
    print(f"   Status: {task1.status.value}")
    print(f"   Completed: {manager.get_completed_count()}/{manager.get_task_count()}")
    
    # Search tasks
    print("\n🔍 Searching for 'python':")
    results = manager.search_tasks("python")
    for task in results:
        print(f"   - {task.title}")
    
    print("\n" + "=" * 40)
    print("✨ Application completed successfully!")


if __name__ == "__main__":
    main()
