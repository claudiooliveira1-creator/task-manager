from app.repositories.task_repository import TaskRepository
from app.models.task_model import Task, TaskStatus

class TaskService:

    @staticmethod
    def list_tasks():
        return TaskRepository.get_all()

    @staticmethod
    def get_task(task_id):
        return TaskRepository.get_by_id(task_id)

    @staticmethod
    def get_user_tasks(user_id):
        return TaskRepository.get_by_user(user_id)

    @staticmethod
    def create_task(data):
        task = Task(
            title=data["title"],
            description=data.get("description"),
            status=TaskStatus(data.get("status", "PENDENTE")),
            user_id=data["user_id"],
            due_date=data.get("due_date")
        )
        return TaskRepository.create(task)

    @staticmethod
    def update_task(task, data):
        if "title" in data:
            task.title = data["title"]
        if "description" in data:
            task.description = data["description"]
        if "status" in data:
            task.status = TaskStatus(data["status"])
        if "due_date" in data:
            task.due_date = data["due_date"]
        
        TaskRepository.update()
        return task

    @staticmethod
    def delete_task(task):
        TaskRepository.delete(task)
