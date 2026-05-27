class User:
    def __init__(self, email, password_hash, id=None):
        self.id = id
        self.email = email
        self.password_hash = password_hash
