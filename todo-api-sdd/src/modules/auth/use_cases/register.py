import bcrypt
from flask import abort


class RegisterUseCase:
    def __init__(self, user_repository, user_serializer):
        self.user_repository = user_repository
        self.user_serializer = user_serializer

    def execute(self, email, password):
        if self.user_repository.find_by_email(email) is not None:
            abort(400, description="email already registered")
        password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
        user = self.user_repository.create(email, password_hash)
        return self.user_serializer.serialize(user)
