FIELDS = ("name", "phone", "group", "email")


def sort_students(students):
    students.sort(key=lambda student: student["name"].casefold())


def add_student(students, name, phone, group, email):
    students.append(dict(zip(FIELDS, (name, phone, group, email))))
    sort_students(students)


def edit_student(students, index, name, phone, group, email):
    if not 0 <= index < len(students):
        raise IndexError("Invalid student number")
    students[index] = dict(zip(FIELDS, (name, phone, group, email)))
    sort_students(students)


def delete_student(students, index):
    if not 0 <= index < len(students):
        raise IndexError("Invalid student number")
    students.pop(index)


def print_students(students):
    print("\nNo. | Name | Phone | Group | Email")
    for i, student in enumerate(students, 1):
        print(f"{i}. " + " | ".join(student[field] for field in FIELDS))
    if not students:
        print("No students")


def read_student():
    return tuple(input(field + ": ").strip() for field in FIELDS)


def menu(students):
    while True:
        command = input("\nadd / edit / delete / print / exit: ").strip().lower()
        try:
            if command == "add":
                add_student(students, *read_student())
                print("Student added")
            elif command == "edit":
                print_students(students)
                index = int(input("Student number: ")) - 1
                if not 0 <= index < len(students):
                    raise IndexError("Invalid student number")
                edit_student(students, index, *read_student())
                print("Student updated")
            elif command == "delete":
                print_students(students)
                delete_student(students, int(input("Student number: ")) - 1)
                print("Student deleted")
            elif command == "print":
                print_students(students)
            elif command == "exit":
                break
            else:
                print("Unknown command")
        except (ValueError, IndexError) as error:
            print("Error:", error)


def main():
    students = []
    add_student(students, "Demydenko Maksym", "0500000001", "KB-251", "maksym@example.com")
    add_student(students, "Bondar Ivan", "0500000002", "KB-251", "ivan@example.com")
    menu(students)


if __name__ == "__main__":
    main()
