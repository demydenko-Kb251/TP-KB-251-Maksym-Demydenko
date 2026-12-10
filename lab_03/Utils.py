import csv
from Student import Student
from StudentList import StudentList


class Utils:
    FIELDS = ("name", "phone", "group", "email")

    @staticmethod
    def loadFromFile(fileName):
        group = StudentList()
        with open(fileName, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            if not set(Utils.FIELDS).issubset(reader.fieldnames or []):
                raise ValueError("CSV must contain name, phone, group, email")
            for row in reader:
                group.addNewElement(Student(*(row[field] for field in Utils.FIELDS)))
        return group

    @staticmethod
    def saveToFile(fileName, group):
        with open(fileName, "w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=Utils.FIELDS)
            writer.writeheader()
            for student in group.students:
                writer.writerow({field: getattr(student, field) for field in Utils.FIELDS})
