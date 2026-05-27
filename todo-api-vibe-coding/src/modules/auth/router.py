from flask import Blueprint, jsonify, request, current_app
from dependency_injector import providers

from src.modules.auth.container import AuthContainer


def register_auth_routes(app):
    auth_bp = Blueprint("auth_bp", __name__)

    def get_container():
        container = AuthContainer()
        container.db.override(providers.Object(current_app.config["db"]))
        return container

    @auth_bp.route("/register", methods=["POST"])
    def register():
        data = request.get_json() or {}
        username = data.get("username")
        password = data.get("password")
        if not username or not password:
            return jsonify({"error": "username and password are required"}), 400
        result = get_container().register_use_case().execute(username, password)
        return jsonify(result), 201

    @auth_bp.route("/login", methods=["POST"])
    def login():
        data = request.get_json() or {}
        username = data.get("username")
        password = data.get("password")
        if not username or not password:
            return jsonify({"error": "username and password are required"}), 400
        result = get_container().login_use_case().execute(username, password)
        return jsonify(result), 200

    app.register_blueprint(auth_bp, url_prefix="/auth")
