from typing import List, Optional, Dict, Any
from datetime import datetime
from app.repositories.task_repository import TaskRepository
from app.models.task import Task

class TaskService:
    def __init__(self, task_repository: TaskRepository):
        self.task_repository = task_repository
    
    def get_all_tasks(self) -> List[Task]:
        """دریافت تمام تسک‌ها"""
        return self.task_repository.get_all()
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """دریافت تسک بر اساس ID"""
        return self.task_repository.get_by_id(task_id)
    
    def create_task(self, task_data: Dict[str, Any]) -> Task:
        """ایجاد تسک جدید با اعتبارسنجی"""
        # اعتبارسنجی ساده
        if not task_data.get("title"):
            raise ValueError("Title is required")
        
        # اطمینان از تاریخ درست
        if task_data.get("due_date") and task_data["due_date"] < datetime.now():
            raise ValueError("Due date cannot be in the past")
            
        return self.task_repository.create(task_data)
    
    def update_task(self, task_id: int, task_data: Dict[str, Any]) -> Optional[Task]:
        """آپدیت تسک با اعتبارسنجی"""
        task = self.task_repository.get_by_id(task_id)
        if not task:
            raise ValueError(f"Task with ID {task_id} not found")
        
        return self.task_repository.update(task_id, task_data)
    
    def delete_task(self, task_id: int) -> bool:
        """حذف تسک"""
        task = self.task_repository.get_by_id(task_id)
        if not task:
            raise ValueError(f"Task with ID {task_id} not found")
            
        return self.task_repository.delete(task_id)
    
    def complete_task(self, task_id: int) -> Optional[Task]:
        """علامت‌زدن تسک به عنوان انجام شده"""
        return self.task_repository.update(task_id, {"is_completed": True})
    
    def get_overdue_tasks(self) -> List[Task]:
        """دریافت تسک‌های دیرکرد دار"""
        return self.task_repository.get_overdue_tasks()
    
    def close_overdue_tasks(self) -> int:
        """بستن خودکار تسک‌های دیرکرد دار"""
        overdue_tasks = self.get_overdue_tasks()
        closed_count = 0
        
        for task in overdue_tasks:
            self.complete_task(task.id)
            closed_count += 1
            
        return closed_count
