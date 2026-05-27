from tinydb import Query
from src.modules.auth.domain.user import User


class UserRepository:
    def __init__(self, db):
        self.table = db.table("users")

    def find_by_email(self, email):
        UserQuery = Query()
        doc = self.table.get(UserQuery.email == email)
        return self._to_entity(doc) if doc else None

    def create(self, email, password_hash):
        doc_id = self.table.insert({"email": email, "password_hash": password_hash})
        return User(id=doc_id, email=email, password_hash=password_hash)

    def _to_entity(self, doc):
        return User(id=doc.doc_id, email=doc["email"], password_hash=doc["password_hash"])
