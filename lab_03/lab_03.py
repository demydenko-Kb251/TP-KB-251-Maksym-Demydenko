import sys
from Student import Student
from Utils import Utils


def read_student():
    return tuple(input(field + ": ").strip() for field in Utils.FIELDS)


def menu(group):
    while True:
        command = input("\nadd / edit / delete / print / exit: ").strip().lower()
        try:
            if command == "add":
                group.add(Student(*read_student()))
                print("Student added")
            elif command == "edit":
                group.display()
                index = int(input("Student number: ")) - 1
                if not 0 <= index < len(group.students):
                    raise IndexError("Invalid student number")
                group.edit(index, *read_student())
                print("Student updated")
            elif command == "delete":
                group.display()
                group.delete(int(input("Student number: ")) - 1)
                print("Student deleted")
            elif command == "print":
                group.display()
            elif command == "exit":
                break
            else:
                print("Unknown command")
        except (ValueError, IndexError) as error:
            print("Error:", error)


def main():
    if len(sys.argv) != 2:
        print("Usage: python lab_03.py lab3.csv")
        return
    try:
        filename = sys.argv[1]
        group = Utils.load(filename)
        print(f"Loaded: {len(group.students)} students")
        menu(group)
        Utils.save(filename, group)
        print("Saved:", filename)
    except (OSError, ValueError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
