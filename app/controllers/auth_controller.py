from flask_smorest import Blueprint
from flask.views import MethodView
from flask_jwt_extended import create_access_token
from app.services.user_service import UserService
from flask import request
from app.security.password_utils import check_password


auth_blp = Blueprint(
    "Auth",
    "auth",
    url_prefix="/api/v3/auth",
    description="Autenticação"
)

@auth_blp.route("/login")
class Login(MethodView):

    def post(self):
        data = request.get_json()
        user = UserService.get_by_email(data["email"])

        if not user or not check_password(data["password"], user.password):
            return {"message": "Credenciais inválidas"}, 401

        access_token = create_access_token(
            identity=str(user.id),
            additional_claims={"role": user.role.value}
        )

        return {"access_token": access_token}
