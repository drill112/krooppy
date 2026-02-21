class User:
    def __init__(self, username, password):
        self._username = username
        self._password = password

    def check_password(self, pwd):
        return self._password == pwd

    def get_username(self):
        return self._username

    def __str__(self):
        return f"User: {self._username}"