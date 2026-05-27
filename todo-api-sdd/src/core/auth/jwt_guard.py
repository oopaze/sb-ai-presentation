from functools import wraps
import jwt
from flask import request, jsonify, g
from src.core.auth import jwt_service


def require_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return jsonify({"error": "missing or invalid Authorization header"}), 401
        token = auth_header[len("Bearer "):]
        try:
            payload = jwt_service.decode_token(token)
        except jwt.InvalidTokenError:
            return jsonify({"error": "invalid or expired token"}), 401
        g.user_id = payload["user_id"]
        return f(*args, **kwargs)
    return decorated
