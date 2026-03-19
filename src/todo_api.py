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
    """Lista todos los TODOs, con filtro opcional por completado."""
    completado_param = request.args.get("completado")
    if completado_param is not None:
        valor = completado_param.lower() == "true"
        return jsonify([t for t in todos if t["completado"] == valor])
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


@app.route("/todos/<int:todo_id>", methods=["PUT"])
def actualizar_todo(todo_id):
    """Actualiza un TODO existente."""
    todo = next((t for t in todos if t["id"] == todo_id), None)
    if todo is None:
        return jsonify({"error": "TODO no encontrado"}), 404

    data = request.get_json(silent=True)
    if data is None or len(data) == 0:
        return jsonify({"error": "Se requiere un cuerpo JSON con al menos un campo"}), 400

    if "titulo" in data:
        todo["titulo"] = data["titulo"]
    if "completado" in data:
        todo["completado"] = data["completado"]
    if "prioridad" in data:
        todo["prioridad"] = data["prioridad"]

    return jsonify(todo)


@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def eliminar_todo(todo_id):
    """Elimina un TODO por ID."""
    todo = next((t for t in todos if t["id"] == todo_id), None)
    if todo is None:
        return jsonify({"error": "TODO no encontrado"}), 404

    todos.remove(todo)
    return jsonify({"mensaje": "TODO eliminado"}), 200


@app.route("/todos/stats", methods=["GET"])
def estadisticas():
    """Retorna estadisticas de los TODOs."""
    total = len(todos)
    completados = sum(1 for t in todos if t["completado"])
    pendientes = total - completados
    por_prioridad = {}
    for t in todos:
        p = t["prioridad"]
        por_prioridad[p] = por_prioridad.get(p, 0) + 1

    return jsonify({
        "total": total,
        "completados": completados,
        "pendientes": pendientes,
        "por_prioridad": por_prioridad,
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
