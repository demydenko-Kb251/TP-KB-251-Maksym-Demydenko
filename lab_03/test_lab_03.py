from Student import Student
from StudentList import StudentList
from Utils import Utils
import pytest


def test_student():
    student = Student("A", "001", "KB", "a@example.com")
    assert (student.name, student.phone, student.group, student.email) == ("A", "001", "KB", "a@example.com")


def test_add_sort():
    group = StudentList()
    group.add(Student("Z", "1", "KB", "z@example.com"))
    group.add(Student("A", "2", "KB", "a@example.com"))
    assert [s.name for s in group.students] == ["A", "Z"]
    assert isinstance(group.students[0], Student)


def test_edit_sort():
    group = StudentList()
    group.add(Student("A", "1", "KB", "a@example.com"))
    group.add(Student("B", "2", "KB", "b@example.com"))
    group.edit(0, "Z", "3", "KB", "z@example.com")
    assert [s.name for s in group.students] == ["B", "Z"]
    assert group.students[1].phone == "3"


def test_delete():
    group = StudentList()
    group.add(Student("A", "1", "KB", "a@example.com"))
    group.delete(0)
    assert group.students == []


def test_invalid_index():
    with pytest.raises(IndexError):
        StudentList().delete(0)


def test_csv_roundtrip(tmp_path):
    group = StudentList()
    group.add(Student("A", "001", "KB", "a@example.com"))
    path = tmp_path / "students.csv"
    Utils.save(path, group)
    loaded = Utils.load(path)
    assert isinstance(loaded.students[0], Student)
    assert vars(loaded.students[0]) == vars(group.students[0])
