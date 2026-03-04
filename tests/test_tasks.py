import pytest
from app.extensions import db
from app.models.user_model import User, UserRole
from app.security.password_utils import hash_password


# =========================
# Helpers
# =========================

def create_user(app, role):
    with app.app_context():
        user = User(
            name="Teste",
            email=f"{role.value.lower()}@test.com",
            password=hash_password("123456"),
            role=role
        )
        db.session.add(user)
        db.session.commit()
        return user.id  # agora retorna apenas o id


def login(client, email):
    response = client.post(
        "/api/v3/auth/login",
        json={
            "email": email,
            "password": "123456"
        }
    )
    return response.json["access_token"]


# =========================
# Tests
# =========================

def test_create_task_requires_gestor(client, app):
    """
    Apenas GESTOR pode criar tarefa.
    COLABORADOR deve receber 403.
    """

    user_id = create_user(app, UserRole.COLABORADOR)
    token = login(client, "colaborador@test.com")

    response = client.post(
        "/api/v3/tasks/",
        json={
            "title": "Nova Task",
            "description": "Teste",
            "user_id": user_id  # corrigido
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 403


def test_create_task_success(client, app):
    """
    GESTOR pode criar tarefa com sucesso.
    """

    gestor_id = create_user(app, UserRole.GESTOR)
    token = login(client, "gestor@test.com")

    response = client.post(
        "/api/v3/tasks/",
        json={
            "title": "Task válida",
            "description": "Descrição teste",
            "user_id": gestor_id  # corrigido
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 201
    assert response.json["title"] == "Task válida"
    assert response.json["status"] == "TaskStatus.PENDENTE"


def test_list_tasks(client, app):
    """
    Deve listar tarefas existentes.
    """

    gestor_id = create_user(app, UserRole.GESTOR)
    token = login(client, "gestor@test.com")

    # cria uma task
    client.post(
        "/api/v3/tasks/",
        json={
            "title": "Task 1",
            "user_id": gestor_id  # corrigido
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    response = client.get(
        "/api/v3/tasks/",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert len(response.json) == 1


def test_get_tasks_by_user(client, app):
    """
    Deve retornar tarefas de um usuário específico.
    """

    gestor_id = create_user(app, UserRole.GESTOR)
    token = login(client, "gestor@test.com")

    client.post(
        "/api/v3/tasks/",
        json={
            "title": "Task user",
            "user_id": gestor_id  # corrigido
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    response = client.get(
        f"/api/v3/tasks/user/{gestor_id}",  # corrigido
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert len(response.json) == 1