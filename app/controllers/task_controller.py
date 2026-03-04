from flask_smorest import Blueprint
from flask.views import MethodView
from marshmallow import Schema, fields
from app.services.task_service import TaskService
from flask_jwt_extended import jwt_required, get_jwt_identity
from flask_jwt_extended import jwt_required, get_jwt
from app.security.permissions import requires_role


blp = Blueprint(
    "Tarefas",
    "tasks",
    url_prefix="/api/v3/tasks",
    description="Operações relacionadas a tarefas"
)

class TaskSchema(Schema):
    id = fields.Int(dump_only=True)
    title = fields.Str(required=True)
    description = fields.Str(required=False, allow_none=True)
    status = fields.Str(required=False, load_default="PENDENTE")
    user_id = fields.Int(required=True)
    due_date = fields.DateTime(required=False, allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

@blp.route("/")
class TaskList(MethodView):

    @jwt_required()  # type: ignore
    @blp.response(200, TaskSchema(many=True))
    def get(self):
        """Lista todas as tarefas"""
        return TaskService.list_tasks()

    @jwt_required()
    @requires_role("GESTOR")
    @blp.arguments(TaskSchema)
    @blp.response(201, TaskSchema)
    def post(self, new_data):
        """Cria uma nova tarefa"""
        return TaskService.create_task(new_data)



@blp.route("/<int:task_id>")
class TaskDetail(MethodView):

    @jwt_required()  # type: ignore
    @blp.response(200, TaskSchema)
    def get(self, task_id):
        """Busca tarefa por ID"""
        return TaskService.get_task(task_id)

    @jwt_required()  # type: ignore
    @blp.arguments(TaskSchema)
    @blp.response(200, TaskSchema)
    def put(self, update_data, task_id):
        """Atualiza tarefa"""
        task = TaskService.get_task(task_id)
        return TaskService.update_task(task, update_data)

    @jwt_required()  # type: ignore
    @blp.response(204)
    def delete(self, task_id):
        """Remove tarefa"""
        task = TaskService.get_task(task_id)
        TaskService.delete_task(task)
        return {}

@blp.route("/user/<int:user_id>")
class UserTasks(MethodView):

    @jwt_required()  # type: ignore
    @blp.response(200, TaskSchema(many=True))
    def get(self, user_id):
        """Lista todas as tarefas de um usuário específico"""
        return TaskService.get_user_tasks(user_id)
