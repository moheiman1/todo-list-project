#!/usr/bin/env python3
"""
Command برای بستن خودکار تسک‌های دیرکرد دار
"""
import sys
import os

# اضافه کردن مسیر پروژه
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.database import SessionLocal
from app.repositories.task_repository import TaskRepository
from app.services.task_service import TaskService

def close_overdue_tasks():
    """بستن خودکار تسک‌های دیرکرد دار"""
    print("🔄 Checking for overdue tasks...")
    
    db = SessionLocal()
    try:
        task_repo = TaskRepository(db)
        task_service = TaskService(task_repo)
        
        # بستن تسک‌های overdue
        closed_count = task_service.close_overdue_tasks()
        
        if closed_count > 0:
            print(f"✅ Closed {closed_count} overdue tasks")
        else:
            print("✅ No overdue tasks found")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    close_overdue_tasks()