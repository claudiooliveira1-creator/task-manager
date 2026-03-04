from flask_smorest import Blueprint
from flask.views import MethodView
from marshmallow import Schema, fields
from app.services.user_service import UserService
from flask_jwt_extended import jwt_required
from app.security.permissions import requires_role


'''O flask_smorest gera a documentação do Swagger automaticamente, com base no que está em um obj BluePrint,
por isso não é possível utilizar o tradicional app.route(...) para fazer as rotas, isso afetaria o swagger.
O mashmallow com seus métodos serializa e desserializa dados'''

blp = Blueprint(
    "Users",
    "users",
    url_prefix="/api/v3/users",
    description="Operações relacionadas a usuários"
)

class UserSchema(Schema):
    name = fields.Str(required=True)
    email = fields.Email(required=True)
    password = fields.Str(required=True, load_only=True)
    role = fields.Str(required=True)

@blp.route("/")
class UserList(MethodView):

    @jwt_required()
    @blp.response(200, UserSchema(many=True))
    def get(self):
        """Lista todos os usuários"""
        return UserService.list_users()

    @jwt_required()
    @requires_role("ADMIN") 
    @blp.arguments(UserSchema)
    @blp.response(201, UserSchema)
    def post(self, new_data):
        """Cria um novo usuário"""
        return UserService.create_user(new_data)

@blp.route("/<int:user_id>")
class UserDetail(MethodView):

    @blp.response(200, UserSchema)
    def get(self, user_id):
        """Busca usuário por ID"""
        return UserService.get_user(user_id)

    @blp.arguments(UserSchema)
    @blp.response(200, UserSchema)
    def put(self, update_data, user_id):
        """Atualiza usuário"""
        user = UserService.get_user(user_id)
        return UserService.update_user(user, update_data)

    @blp.response(204)
    def delete(self, user_id):
        """Remove usuário"""
        user = UserService.get_user(user_id)
        UserService.delete_user(user)
        return {}
