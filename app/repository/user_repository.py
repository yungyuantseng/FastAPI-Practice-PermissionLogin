class UserRepository:
    def __init__(self, data):
        self.data = data
    def get_by_user_id(self, user_id):
        if user_id in self.data:
            return self.data[user_id]
        else:
            return None