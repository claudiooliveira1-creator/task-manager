from flask import Flask, app
from .extensions import db, api, jwt
from .controllers.user_controller import blp as UserBlueprint
from .controllers.task_controller import blp as TaskBlueprint
from config import Config
from app.controllers.auth_controller import auth_blp
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    api.init_app(app)
    jwt.init_app(app)

    app.register_blueprint(auth_blp)
    api.register_blueprint(UserBlueprint)
    api.register_blueprint(TaskBlueprint)
    bcrypt.init_app(app)

    with app.app_context():
        db.create_all()

    return app
