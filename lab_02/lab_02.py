import csv
import sys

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


def load_students(filename):
    with open(filename, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames or not set(FIELDS).issubset(reader.fieldnames):
            raise ValueError("CSV must contain name,phone,group,email")
        students = [{field: row[field] for field in FIELDS} for row in reader]
    sort_students(students)
    return students


def save_students(filename, students):
    with open(filename, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)


def main():
    if len(sys.argv) != 2:
        print("Usage: python lab_02.py lab2.csv")
        return
    filename = sys.argv[1]
    try:
        students = load_students(filename)
        print(f"Loaded: {len(students)} students")
        menu(students)
        save_students(filename, students)
        print("Saved:", filename)
    except (OSError, ValueError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
