def test_create_user_requires_admin(client, app):

    # cria usuário COLABORADOR
    from app.models.user_model import User, UserRole
    from app.extensions import db
    from flask_bcrypt import Bcrypt

    bcrypt = Bcrypt()

    with app.app_context():
        user = User(
            name="User",
            email="user@test.com",
            password=bcrypt.generate_password_hash("123456").decode(),
            role=UserRole.COLABORADOR
        )
        db.session.add(user)
        db.session.commit()

    # login
    login = client.post("/api/v3/auth/login", json={
        "email": "user@test.com",
        "password": "123456"
    })

    token = login.json["access_token"]

    # tenta criar usuário
    response = client.post(
        "/api/v3/users/",
        json={
            "name": "Novo",
            "email": "novo@test.com",
            "password": "123456",
            "role": "COLABORADOR"
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 403