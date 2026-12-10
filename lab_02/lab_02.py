import csv
from sys import argv

# Based on the teacher's lab_01.py example.
# A sorted list of dictionaries; four fields for each student.
FIELDS = ("name", "phone", "group", "email")
students = []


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


def loadFromFile(fileName):
    with open(fileName, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if not set(FIELDS).issubset(reader.fieldnames or []):
            raise ValueError("CSV must contain name, phone, group, email")
        students.clear()
        for row in reader:
            insertSorted({field: row[field] for field in FIELDS})
    print(f"Loaded: {len(students)} students")


def saveToFile(fileName):
    with open(fileName, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)
    print(f"Saved: {fileName}")


def main():
    if len(argv) != 2:
        print("Usage: python lab_02.py lab2.csv")
        return
    fileName = argv[1]
    loadFromFile(fileName)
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
                saveToFile(fileName)
                print("Exit()")
                break
            case _:
                print("Wrong choice")


if __name__ == "__main__":
    main()
