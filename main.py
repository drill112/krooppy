from student import Student
from teacher import Teacher

students = []
teachers = []
courses = []


def menu():
    while True:
        print("\n===== СИСТЕМА КУРСОВ =====")
        print("1. Создать студента")
        print("2. Создать преподавателя")
        print("3. Создать курс")
        print("4. Записать студента на курс")
        print("5. Поставить оценку")
        print("6. Показать курсы")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            name = input("Имя студента: ")
            pwd = input("Пароль: ")
            students.append(Student(name, pwd))
            print("Студент создан!")

        elif choice == "2":
            name = input("Имя преподавателя: ")
            pwd = input("Пароль: ")
            teachers.append(Teacher(name, pwd))
            print("Преподаватель создан!")

        elif choice == "3":
            if not teachers:
                print("Нет преподавателей!")
                continue
            name = input("Название курса: ")
            teacher = teachers[0]
            course = teacher.create_course(name)
            courses.append(course)
            print("Курс создан!")

        elif choice == "4":
            if not students or not courses:
                print("Нет студентов или курсов!")
                continue
            student = students[0]
            course = courses[0]
            student.enroll(course)
            print("Студент записан!")

        elif choice == "5":
            if not courses:
                print("Нет курсов!")
                continue
            course = courses[0]
            if not course.students:
                print("Нет студентов на курсе!")
                continue
            grade = int(input("Введите оценку: "))
            course.set_grade(course.students[0], grade)
            print("Оценка выставлена!")

        elif choice == "6":
            for course in courses:
                print(course)
                print("Студенты:")
                for student in course.students:
                    grade = course.grades.get(student.get_username(), "Нет оценки")
                    print(f"  {student.get_username()} - {grade}")

        elif choice == "0":
            print("Выход...")
            break

        else:
            print("Неверный выбор!")


if __name__ == "__main__":
    menu()