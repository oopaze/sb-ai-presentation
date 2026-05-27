class Todo:
    def __init__(self, title, description, status, user_id, id=None):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.user_id = user_id