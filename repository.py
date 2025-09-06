from models import User
from datetime import datetime

class UserRepository:
    def __init__(self):
        self.users = [
            User(id=1, name="Alice", updated_at=datetime.utcnow()),
            User(id=2, name="Bob", updated_at=datetime.utcnow())
        ]

    def list(self):
        return self.users

    def get(self, user_id: int):
        return next((u for u in self.users if u.id == user_id), None)

    def add(self, name: str):
        new_user = User(id=len(self.users)+1, name=name, updated_at=datetime.utcnow())
        self.users.append(new_user)
        return new_user

    def update(self, user_id: int, name: str):
        user = self.get(user_id)
        if user:
            user.name = name
            user.updated_at = datetime.utcnow()
            return user
        return None

    def delete(self, user_id: int):
        initial_len = len(self.users)
        self.users = [u for u in self.users if u.id != user_id]
        return len(self.users) < initial_len
