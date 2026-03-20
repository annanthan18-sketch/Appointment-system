class Person:
    def __init__(self, ame):
        self.name = name


class User(Person):
    def __init__(self, user_id, name, email):
        super().__init__(name)
        self.user_id = user_id
        self.email = email

    def display_user(self):
        return f"{self.user_id} - {self.name} ({self.email})"
      
