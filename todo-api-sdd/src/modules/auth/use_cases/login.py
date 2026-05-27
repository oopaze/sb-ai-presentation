import bcrypt
from flask import abort
from src.core.auth import jwt_service


class LoginUseCase:
    def __init__(self, user_repository):
        self.user_repository = user_repository

    def execute(self, email, password):
        user = self.user_repository.find_by_email(email)
        if user is None or not bcrypt.checkpw(password.encode(), user.password_hash.encode()):
            abort(401, description="invalid credentials")
        return {"token": jwt_service.create_token(user.id)}
