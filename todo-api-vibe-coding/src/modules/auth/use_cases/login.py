from flask import abort
from werkzeug.security import check_password_hash

from src.core.auth import create_token


class LoginUseCase:
    def __init__(self, user_repository):
        self.user_repository = user_repository

    def execute(self, username, password):
        user = self.user_repository.find_by_username(username)
        if user is None or not check_password_hash(user.password_hash, password):
            abort(401)
        return {"token": create_token(user.id)}
