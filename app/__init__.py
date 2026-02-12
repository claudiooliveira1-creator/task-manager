from flask import Flask
from .extensions import db, api
from .controllers.user_controller import blp as UserBlueprint
from config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    api.init_app(app)

    api.register_blueprint(UserBlueprint)

    with app.app_context():
        db.create_all()

    return app
