from functools import wraps
from flask_jwt_extended import get_jwt
from flask import jsonify

def requires_role(*allowed_roles):
    """
    Decorator para restringir acesso baseado na role do usuário.
    Pode receber uma ou várias roles.
    Ex: @requires_role("GESTOR", "ADMIN")
    """

    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            claims = get_jwt()
            user_role = claims.get("role")

            if user_role not in allowed_roles:
                return jsonify({
                    "message": "Você não tem permissão para acessar este recurso"
                }), 403

            return fn(*args, **kwargs)

        return wrapper
    return decorator
