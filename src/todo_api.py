"""
API simple de TODOs usando Flask.
NOTA: Esta API esta incompleta — faltan endpoints y validaciones.
"""

from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)

# Base de datos en memoria
todos = [
    {
        "id": 1,
        "titulo": "Aprender Claude Code",
        "completado": False,
        "creado": "2025-01-01T00:00:00",
        "prioridad": "alta",
    },
    {
        "id": 2,
        "titulo": "Hacer el workshop",
        "completado": False,
        "creado": "2025-01-01T00:00:00",
        "prioridad": "media",
    },
]

next_id = 3


@app.route("/todos", methods=["GET"])
def listar_todos():
    """Lista todos los TODOs."""
    return jsonify(todos)


@app.route("/todos/<int:todo_id>", methods=["GET"])
def obtener_todo(todo_id):
    """Obtiene un TODO por ID."""
    todo = next((t for t in todos if t["id"] == todo_id), None)
    if todo is None:
        return jsonify({"error": "TODO no encontrado"}), 404
    return jsonify(todo)


@app.route("/todos", methods=["POST"])
def crear_todo():
    """Crea un nuevo TODO."""
    global next_id

    data = request.get_json()
    if not data or "titulo" not in data:
        return jsonify({"error": "El campo 'titulo' es requerido"}), 400

    nuevo_todo = {
        "id": next_id,
        "titulo": data["titulo"],
        "completado": False,
        "creado": datetime.now().isoformat(),
        "prioridad": data.get("prioridad", "media"),
    }

    todos.append(nuevo_todo)
    next_id += 1
    return jsonify(nuevo_todo), 201


# TODO: Implementar PUT /todos/<id> para actualizar un TODO
# TODO: Implementar DELETE /todos/<id> para eliminar un TODO
# TODO: Implementar GET /todos?completado=true para filtrar
# TODO: Implementar GET /todos/stats para estadisticas


if __name__ == "__main__":
    app.run(debug=True, port=5000)
