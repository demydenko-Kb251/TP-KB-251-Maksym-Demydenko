from sys import argv
from Student import Student
from Utils import Utils


def readStudent():
    name = input("Please enter student name: ").strip()
    phone = input("Please enter student phone: ").strip()
    group = input("Please enter student group: ").strip()
    email = input("Please enter student email: ").strip()
    return Student(name, phone, group, email)


def main():
    if len(argv) != 2:
        print("Usage: python lab_03.py lab3.csv")
        return
    fileName = argv[1]
    group = Utils.loadFromFile(fileName)
    print(f"Loaded: {len(group.students)} students")
    while True:
        chouse = input("Please specify the action [ C create, U update, D delete, P print, X exit ] ").strip().lower()
        match chouse:
            case "c":
                print("New element will be created:")
                group.addNewElement(readStudent())
                print("New element has been added")
                group.printAllList()
            case "u":
                print("Existing element will be updated")
                name = input("Please enter name to be updated: ").strip()
                if group.findElement(name) == -1:
                    print("Element was not found")
                else:
                    group.updateElement(name, readStudent())
                    print("Element has been updated")
                group.printAllList()
            case "d":
                print("Element will be deleted")
                name = input("Please enter name to be deleted: ").strip()
                if group.deleteElement(name):
                    print("Element has been deleted")
                else:
                    print("Element was not found")
            case "p":
                print("List will be printed")
                group.printAllList()
            case "x":
                Utils.saveToFile(fileName, group)
                print(f"Saved: {fileName}")
                print("Exit()")
                break
            case _:
                print("Wrong choice")


if __name__ == "__main__":
    main()
