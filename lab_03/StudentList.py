from Student import Student


class StudentList:
    def __init__(self):
        self.students = []

    def sort(self):
        self.students.sort(key=lambda student: student.name.casefold())

    def add(self, student):
        self.students.append(student)
        self.sort()

    def edit(self, index, name, phone, group, email):
        if not 0 <= index < len(self.students):
            raise IndexError("Invalid student number")
        self.students[index] = Student(name, phone, group, email)
        self.sort()

    def delete(self, index):
        if not 0 <= index < len(self.students):
            raise IndexError("Invalid student number")
        self.students.pop(index)

    def display(self):
        print("\nNo. | Name | Phone | Group | Email")
        for i, student in enumerate(self.students, 1):
            print(f"{i}. {student}")
        if not self.students:
            print("No students")
