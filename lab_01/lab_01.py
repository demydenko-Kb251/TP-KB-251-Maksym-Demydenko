# Based on the teacher's lab_01.py example.
# A sorted list of dictionaries; four fields for each student.
FIELDS = ("name", "phone", "group", "email")
students = [
    {'name': 'Bob', 'phone': '0500000001', 'group': 'KB-251', 'email': 'bob@example.com'},
    {'name': 'Demydenko Maksym', 'phone': '0500000002', 'group': 'KB-251', 'email': 'maksym@example.com'},
    {'name': 'Emma', 'phone': '0500000003', 'group': 'KB-251', 'email': 'emma@example.com'},
    {'name': 'Jon', 'phone': '0500000004', 'group': 'KB-251', 'email': 'jon@example.com'},
    {'name': 'Zak', 'phone': '0500000005', 'group': 'KB-251', 'email': 'zak@example.com'},
]


def printAllList():
    for elem in students:
        print("Student name is " + elem["name"] + ", Phone is " + elem["phone"]
              + ", Group is " + elem["group"] + ", Email is " + elem["email"])


def readStudent():
    name = input("Please enter student name: ").strip()
    phone = input("Please enter student phone: ").strip()
    group = input("Please enter student group: ").strip()
    email = input("Please enter student email: ").strip()
    return dict(zip(FIELDS, (name, phone, group, email)))


def insertSorted(newItem):
    # Find the insert position, as in the original example.
    insertPosition = 0
    for item in students:
        if newItem["name"].casefold() > item["name"].casefold():
            insertPosition += 1
        else:
            break
    students.insert(insertPosition, newItem)


def addNewElement(newItem=None):
    if newItem is None:
        newItem = readStudent()
    insertSorted(newItem)
    print("New element has been added")


def findElement(name):
    for item in students:
        if name.casefold() == item["name"].casefold():
            return students.index(item)
    return -1


def deleteElement(name=None):
    if name is None:
        name = input("Please enter name to be deleted: ").strip()
    deletePosition = findElement(name)
    if deletePosition == -1:
        print("Element was not found")
        return False
    del students[deletePosition]
    print("Element has been deleted")
    return True


def updateElement(name=None, newItem=None):
    if name is None:
        name = input("Please enter name to be updated: ").strip()
    updatePosition = findElement(name)
    if updatePosition == -1:
        print("Element was not found")
        return False
    if newItem is None:
        newItem = readStudent()
    # Delete the old record and insert the updated one in sorted order.
    del students[updatePosition]
    insertSorted(newItem)
    print("Element has been updated")
    return True


def main():
    while True:
        chouse = input("Please specify the action [ C create, U update, D delete, P print, X exit ] ").strip().lower()
        match chouse:
            case "c":
                print("New element will be created:")
                addNewElement()
                printAllList()
            case "u":
                print("Existing element will be updated")
                updateElement()
                printAllList()
            case "d":
                print("Element will be deleted")
                deleteElement()
            case "p":
                print("List will be printed")
                printAllList()
            case "x":
                print("Exit()")
                break
            case _:
                print("Wrong choice")


if __name__ == "__main__":
    main()
