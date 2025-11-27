from sqlalchemy.orm import Session
from app.models.task import Task
from typing import List, Optional, Dict, Any
from datetime import datetime

class TaskRepository:
    def __init__(self, db: Session):
        self.db = db
    
    def get_all(self) -> List[Task]:
        return self.db.query(Task).all()
    
    def get_by_id(self, task_id: int) -> Optional[Task]:
        return self.db.query(Task).filter(Task.id == task_id).first()
    
    def create(self, task_data: Dict[str, Any]) -> Task:
        task = Task(**task_data)
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        return task
    
    def update(self, task_id: int, task_data: Dict[str, Any]) -> Optional[Task]:
        task = self.get_by_id(task_id)
        if task:
            for key, value in task_data.items():
                setattr(task, key, value)
            self.db.commit()
            self.db.refresh(task)
        return task
    
    def delete(self, task_id: int) -> bool:
        task = self.get_by_id(task_id)
        if task:
            self.db.delete(task)
            self.db.commit()
            return True
        return False
    
    def get_overdue_tasks(self) -> List[Task]:
        from sqlalchemy import and_, not_
        return self.db.query(Task).filter(
            and_(
                not_(Task.is_completed),
                Task.due_date < datetime.now()
            )
        ).all()
    
    def get_completed_tasks(self) -> List[Task]:
        return self.db.query(Task).filter(Task.is_completed == True).all()
    
    def get_pending_tasks(self) -> List[Task]:
        return self.db.query(Task).filter(Task.is_completed == False).all()
