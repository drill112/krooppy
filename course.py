class Course:
    def __init__(self, name, teacher):
        self.name = name
        self.teacher = teacher
        self.students = []
        self.grades = {}

    def add_student(self, student):
        if student not in self.students:
            self.students.append(student)

    def set_grade(self, student, grade):
        if student in self.students:
            self.grades[student.get_username()] = grade
        else:
            print("Студент не записан на курс!")

    def __str__(self):
        return f"Course: {self.name}, Teacher: {self.teacher.get_username()}"