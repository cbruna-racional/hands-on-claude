"""Tests para la API de TODOs."""
import pytest
from src.todo_api import app, todos, next_id


@pytest.fixture(autouse=True)
def reset_todos():
    """Restaura el estado inicial de todos antes de cada test."""
    todos.clear()
    todos.extend([
        {"id": 1, "titulo": "Aprender Claude Code", "completado": False,
         "creado": "2025-01-01T00:00:00", "prioridad": "alta"},
        {"id": 2, "titulo": "Hacer el workshop", "completado": False,
         "creado": "2025-01-01T00:00:00", "prioridad": "media"},
    ])
    import src.todo_api as api
    api.next_id = 3


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


# --- GET /todos ---

def test_listar_todos(client):
    resp = client.get("/todos")
    assert resp.status_code == 200
    data = resp.get_json()
    assert len(data) == 2


def test_filtrar_completados_false(client):
    resp = client.get("/todos?completado=false")
    assert resp.status_code == 200
    data = resp.get_json()
    assert all(not t["completado"] for t in data)


def test_filtrar_completados_true(client):
    todos[0]["completado"] = True
    resp = client.get("/todos?completado=true")
    assert resp.status_code == 200
    data = resp.get_json()
    assert len(data) == 1
    assert data[0]["id"] == 1


# --- GET /todos/<id> ---

def test_obtener_todo_existente(client):
    resp = client.get("/todos/1")
    assert resp.status_code == 200
    assert resp.get_json()["titulo"] == "Aprender Claude Code"


def test_obtener_todo_no_existente(client):
    resp = client.get("/todos/999")
    assert resp.status_code == 404


# --- POST /todos ---

def test_crear_todo(client):
    resp = client.post("/todos", json={"titulo": "Nuevo TODO", "prioridad": "baja"})
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["titulo"] == "Nuevo TODO"
    assert data["completado"] is False
    assert data["prioridad"] == "baja"


def test_crear_todo_sin_titulo(client):
    resp = client.post("/todos", json={"prioridad": "alta"})
    assert resp.status_code == 400


# --- PUT /todos/<id> ---

def test_actualizar_todo(client):
    resp = client.put("/todos/1", json={"completado": True, "titulo": "Actualizado"})
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["completado"] is True
    assert data["titulo"] == "Actualizado"


def test_actualizar_todo_no_existente(client):
    resp = client.put("/todos/999", json={"titulo": "X"})
    assert resp.status_code == 404


def test_actualizar_todo_sin_body(client):
    resp = client.put("/todos/1", json={})
    assert resp.status_code == 400


# --- DELETE /todos/<id> ---

def test_eliminar_todo(client):
    resp = client.delete("/todos/1")
    assert resp.status_code == 200
    assert client.get("/todos/1").status_code == 404


def test_eliminar_todo_no_existente(client):
    resp = client.delete("/todos/999")
    assert resp.status_code == 404


# --- GET /todos/stats ---

def test_estadisticas(client):
    todos[0]["completado"] = True
    resp = client.get("/todos/stats")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["total"] == 2
    assert data["completados"] == 1
    assert data["pendientes"] == 1
    assert data["por_prioridad"]["alta"] == 1
    assert data["por_prioridad"]["media"] == 1


def test_estadisticas_sin_todos(client):
    todos.clear()
    resp = client.get("/todos/stats")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["total"] == 0
    assert data["completados"] == 0
    assert data["pendientes"] == 0
