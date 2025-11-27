from app.core.database import SessionLocal
from app.repositories.task_repository import TaskRepository
from datetime import datetime, timedelta

def test_repository():
    print("🚀 Starting repository test...")
    

    db = SessionLocal()
    try:

        repo = TaskRepository(db)
        
        print("✅ Repository created successfully")
        
        task1 = repo.create({
            "title": "تسک تست ۱",
            "description": "این یک تسک تست است",
            "due_date": datetime.now() + timedelta(days=1)  # فردا
        })
        print(f"✅ Task 1 created: {task1.title} (ID: {task1.id})")

        task2 = repo.create({
            "title": "تسک تست ۲", 
            "description": "تسک تستی دیگر",
            "due_date": datetime.now() - timedelta(days=1)
        })
        print(f"✅ Task 2 created: {task2.title} (ID: {task2.id})")

        task3 = repo.create({
            "title": "تسک تست ۳",
            "description": "تسک بدون تاریخ سررسید"
        })
        print(f"✅ Task 3 created: {task3.title} (ID: {task3.id})")
        
        print("\n--- Testing Repository Methods ---")

        all_tasks = repo.get_all()
        print(f"📋 Total tasks: {len(all_tasks)}")
        
        found_task = repo.get_by_id(task1.id)
        if found_task:
            print(f"🔍 Found task by ID: {found_task.title}")

        overdue_tasks = repo.get_overdue_tasks()
        print(f"⚠️ Overdue tasks: {len(overdue_tasks)}")
        for task in overdue_tasks:
            print(f"   - {task.title} (Due: {task.due_date})")

        pending_tasks = repo.get_pending_tasks()
        print(f"⏳ Pending tasks: {len(pending_tasks)}")

        updated_task = repo.update(task1.id, {
            "is_completed": True,
            "title": "تسک تست ۱ - ویرایش شده"
        })
        if updated_task:
            print(f"🔄 Task updated: {updated_task.title} - Completed: {updated_task.is_completed}")
        completed_tasks = repo.get_completed_tasks()
        print(f"✅ Completed tasks: {len(completed_tasks)}")
        
        print("\n🎉 All repository tests completed successfully!")
        
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()
        print("🔒 Database connection closed")

if __name__ == "__main__":
    test_repository()
