from flask import abort
from werkzeug.security import generate_password_hash


class RegisterUseCase:
    def __init__(self, user_repository):
        self.user_repository = user_repository

    def execute(self, username, password):
        if self.user_repository.find_by_username(username):
            abort(409)
        password_hash = generate_password_hash(password)
        user = self.user_repository.create(username, password_hash)
        return {"id": user.id, "username": user.username}
