from lab_02 import add_student, edit_student, delete_student, load_students, save_students
import pytest


def test_add_and_sort():
    students = []
    add_student(students, "Z", "1", "KB", "z@example.com")
    add_student(students, "A", "2", "KB", "a@example.com")
    assert [s["name"] for s in students] == ["A", "Z"]
    assert students[0]["phone"] == "2"


def test_edit_and_sort():
    students = []
    add_student(students, "A", "1", "KB", "a@example.com")
    add_student(students, "B", "2", "KB", "b@example.com")
    edit_student(students, 0, "Z", "3", "KB", "z@example.com")
    assert [s["name"] for s in students] == ["B", "Z"]
    assert students[1]["phone"] == "3"


def test_delete():
    students = []
    add_student(students, "A", "1", "KB", "a@example.com")
    delete_student(students, 0)
    assert students == []


def test_invalid_index():
    with pytest.raises(IndexError):
        delete_student([], 0)


def test_csv_roundtrip(tmp_path):
    students = []
    add_student(students, "A", "001", "KB", "a@example.com")
    path = tmp_path / "students.csv"
    save_students(path, students)
    assert load_students(path) == students
