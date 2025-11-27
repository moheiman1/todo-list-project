from app.core.database import SessionLocal
from app.repositories.task_repository import TaskRepository
from app.services.task_service import TaskService
from datetime import datetime, timedelta

def test_service():
    print("🚀 Starting service test...")
    
    db = SessionLocal()
    try:

        task_repo = TaskRepository(db)
        task_service = TaskService(task_repo)
        
        print("✅ Service created successfully")

        new_task = task_service.create_task({
            "title": "تسک ایجاد شده با Service",
            "description": "این تسک با service ایجاد شده",
            "due_date": datetime.now() + timedelta(days=2)
        })
        print(f"✅ Task created with service: {new_task.title}")

        try:
            task_service.create_task({"description": "تسک بدون عنوان"})
        except ValueError as e:
            print(f"✅ Validation works: {e}")

        completed_task = task_service.complete_task(1)  # تسک اول رو complete کن
        if completed_task:
            print(f"✅ Task completed: {completed_task.title}")
        
        closed_count = task_service.close_overdue_tasks()
        print(f"✅ Auto-closed {closed_count} overdue tasks")

        all_tasks = task_service.get_all_tasks()
        print(f"📋 Total tasks in system: {len(all_tasks)}")
        
        print("\n🎉 All service tests completed successfully!")
        
    except Exception as e:
        print(f"❌ Error during service testing: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()
        print("🔒 Database connection closed")

if __name__ == "__main__":
    test_service()
