from app.repositories.user_repository import UserRepository
from app.models.user_model import User, UserRole
from app.security.password_utils import hash_password

class UserService:

    @staticmethod
    def list_users():
        return UserRepository.get_all()
    
    @staticmethod
    def get_by_email(email):
        return UserRepository.get_by_email(email)

    @staticmethod
    def get_user(user_id):
        return UserRepository.get_by_id(user_id)

    def create_user(data):
        user = User(
            name=data["name"],
            email=data["email"],
            password=hash_password(data["password"]),  
            role=UserRole(data["role"])
        )
        return UserRepository.create(user)

    @staticmethod
    def update_user(user, data):
        user.name = data["name"]
        user.email = data["email"]
        UserRepository.update()
        return user

    @staticmethod
    def delete_user(user):
        UserRepository.delete(user)
