from user import User


class Student(User):
    def __init__(self, username, password):
        super().__init__(username, password)
        self.courses = []

    def enroll(self, course):
        if course not in self.courses:
            self.courses.append(course)
            course.add_student(self)

    def __str__(self):
        return f"Student: {self._username}"