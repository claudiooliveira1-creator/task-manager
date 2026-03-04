from app.models.user_model import User, UserRole
from app.extensions import db
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt()

def test_login_success(client, app):

    with app.app_context():
        user = User(
            name="Admin",
            email="admin@test.com",
            password=bcrypt.generate_password_hash("123456").decode(),
            role=UserRole.ADMIN
        )
        db.session.add(user)
        db.session.commit()

    response = client.post("/api/v3/auth/login", json={
        "email": "admin@test.com",
        "password": "123456"
    })

    assert response.status_code == 200
    assert "access_token" in response.json