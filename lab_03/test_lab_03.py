from Student import Student
from StudentList import StudentList
from Utils import Utils


def student(name):
    return Student(name, "0500000000", "KB-251", "test@example.com")


def test_student():
    s = student("Bob")
    assert (s.name, s.phone, s.group, s.email) == ("Bob", "0500000000", "KB-251", "test@example.com")


def test_add_and_sort():
    group = StudentList()
    group.addNewElement(student("Zak"))
    group.addNewElement(student("Bob"))
    assert [s.name for s in group.students] == ["Bob", "Zak"]
    assert all(isinstance(s, Student) for s in group.students)


def test_update_and_sort():
    group = StudentList()
    group.addNewElement(student("Bob"))
    group.addNewElement(student("Zak"))
    replacement = student("Adam")
    assert group.updateElement("Zak", replacement)
    assert group.students[0] is replacement
    assert [s.name for s in group.students] == ["Adam", "Bob"]


def test_delete():
    group = StudentList()
    group.addNewElement(student("Bob"))
    assert group.deleteElement("Bob")
    assert group.students == []


def test_missing_record():
    group = StudentList()
    assert not group.deleteElement("Nobody")
    assert not group.updateElement("Nobody", student("Adam"))


def test_csv_roundtrip(tmp_path):
    path = tmp_path / "students.csv"
    group = StudentList()
    group.addNewElement(student("Zak"))
    group.addNewElement(student("Bob"))
    Utils.saveToFile(path, group)
    loaded = Utils.loadFromFile(path)
    assert [vars(s) for s in loaded.students] == [vars(s) for s in group.students]
    assert all(isinstance(s, Student) for s in loaded.students)
