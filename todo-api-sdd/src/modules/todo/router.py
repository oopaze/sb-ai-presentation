from flask import Blueprint, jsonify, request, current_app, g
from dependency_injector import providers

from src.modules.todo.container import TodoContainer
from src.core.auth.jwt_guard import require_auth


def register_todo_routes(app):
    todo_bp = Blueprint("todo_bp", __name__)

    def get_container():
        container = TodoContainer()
        container.db.override(providers.Object(current_app.config["db"]))
        return container

    @todo_bp.route("/", methods=["POST"])
    @require_auth
    def create_todo():
        data = request.get_json() or {}
        title = data.get("title")
        description = data.get("description")
        status = data.get("status", "pending")
        if not title or not description:
            return jsonify({"error": "title and description are required"}), 400
        if status not in ("pending", "in_progress", "done"):
            return jsonify({"error": "status must be pending, in_progress, or done"}), 400
        result = get_container().create_todo_use_case().execute(title, description, status, g.user_id)
        return jsonify(result), 201

    @todo_bp.route("/", methods=["GET"])
    @require_auth
    def list_todos():
        result = get_container().list_todo_use_case().execute(g.user_id)
        return jsonify(result), 200

    @todo_bp.route("/<int:id>", methods=["GET"])
    @require_auth
    def get_todo(id):
        result = get_container().get_todo_by_id_use_case().execute(id, g.user_id)
        return jsonify(result), 200

    @todo_bp.route("/<int:id>", methods=["PUT"])
    @require_auth
    def update_todo(id):
        data = request.get_json() or {}
        allowed = {"title", "description", "status"}
        update_data = {k: v for k, v in data.items() if k in allowed}
        if "status" in update_data and update_data["status"] not in ("pending", "in_progress", "done"):
            return jsonify({"error": "status must be pending, in_progress, or done"}), 400
        result = get_container().update_todo_use_case().execute(id, g.user_id, update_data)
        return jsonify(result), 200

    @todo_bp.route("/<int:id>", methods=["DELETE"])
    @require_auth
    def delete_todo(id):
        get_container().delete_todo_use_case().execute(id, g.user_id)
        return "", 204

    app.register_blueprint(todo_bp, url_prefix="/todos")
