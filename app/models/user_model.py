from app.extensions import db

import enum

class UserRole(enum.Enum):
    ADMIN = "ADMIN"
    GESTOR = "GESTOR"
    COLABORADOR = "COLABORADOR"

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)

    role = db.Column(db.Enum(UserRole), nullable=False, default=UserRole.COLABORADOR)

    def __repr__(self):
        return f"<User {self.name}>"
