class UserSerializer:
    def serialize(self, user):
        return {"id": user.id, "email": user.email}
