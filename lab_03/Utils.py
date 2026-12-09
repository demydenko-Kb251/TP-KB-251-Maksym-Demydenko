import csv
from Student import Student
from StudentList import StudentList


class Utils:
    FIELDS = ("name", "phone", "group", "email")

    @staticmethod
    def load(filename):
        group = StudentList()
        with open(filename, encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            if not reader.fieldnames or not set(Utils.FIELDS).issubset(reader.fieldnames):
                raise ValueError("CSV must contain name,phone,group,email")
            for row in reader:
                group.add(Student(*(row[field] for field in Utils.FIELDS)))
        return group

    @staticmethod
    def save(filename, group):
        with open(filename, "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(Utils.FIELDS)
            for student in group.students:
                writer.writerow((student.name, student.phone, student.group, student.email))
