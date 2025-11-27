
from app.core.database import SessionLocal
from app.repositories.task_repository import TaskRepository
from datetime import datetime, timedelta

def create_test_tasks():
    db = SessionLocal()
    try:
        repo = TaskRepository(db)
        
        print("🔄 Creating test tasks...")
        
        # ایجاد تسک‌های تست
        tasks = [
            {
                "title": "تسک تست ۱ - فردا",
                "description": "این تسک برای فردا است",
                "due_date": datetime.now() + timedelta(days=1)
            },
            {
                "title": "تسک تست ۲ - دیروز (Overdue)", 
                "description": "این تسک overdue است",
                "due_date": datetime.now() - timedelta(days=1)
            },
            {
                "title": "تسک تست ۳ - بدون تاریخ",
                "description": "این تسک تاریخ ندارد"
            }
        ]
        
        for task_data in tasks:
            task = repo.create(task_data)
            print(f"✅ Created: {task.title} (Due: {task.due_date})")
            
        print("🎉 Test tasks created successfully!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    create_test_tasks()