from Student import Student


class StudentList:
    def __init__(self):
        self.students = []

    def printAllList(self):
        for elem in self.students:
            print(elem)

    def insertSorted(self, newItem):
        insertPosition = 0
        for item in self.students:
            if newItem.name.casefold() > item.name.casefold():
                insertPosition += 1
            else:
                break
        self.students.insert(insertPosition, newItem)

    def addNewElement(self, newItem):
        self.insertSorted(newItem)

    def findElement(self, name):
        for item in self.students:
            if name.casefold() == item.name.casefold():
                return self.students.index(item)
        return -1

    def deleteElement(self, name):
        deletePosition = self.findElement(name)
        if deletePosition == -1:
            return False
        del self.students[deletePosition]
        return True

    def updateElement(self, name, newItem):
        updatePosition = self.findElement(name)
        if updatePosition == -1:
            return False
        del self.students[updatePosition]
        self.insertSorted(newItem)
        return True
