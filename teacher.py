from user import User
from course import Course


class Teacher(User):
    def create_course(self, course_name):
        return Course(course_name, self)

    def __str__(self):
        return f"Teacher: {self._username}"