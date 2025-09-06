from repository import UserRepository

class UserService:
    def __init__(self):
        self.repo = UserRepository()

    def get_all(self):
        return self.repo.list()

    def get_one(self, user_id: int):
        return self.repo.get(user_id)

    def create(self, name: str):
        return self.repo.add(name)

    def update(self, user_id: int, name: str):
        return self.repo.update(user_id, name)

    def delete(self, user_id: int):
        return self.repo.delete(user_id)
