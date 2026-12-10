import pytest
import lab_02 as lab


def student(name):
    return dict(zip(lab.FIELDS, (name, "0500000000", "KB-251", "test@example.com")))


@pytest.fixture(autouse=True)
def reset():
    lab.students.clear()
    yield
    lab.students.clear()


def test_add_and_sort():
    lab.addNewElement(student("Zak"))
    lab.addNewElement(student("Bob"))
    assert [s["name"] for s in lab.students] == ["Bob", "Zak"]


def test_update_and_sort():
    lab.addNewElement(student("Bob"))
    lab.addNewElement(student("Zak"))
    assert lab.updateElement("Zak", student("Adam"))
    assert lab.students[0] == student("Adam")
    assert [s["name"] for s in lab.students] == ["Adam", "Bob"]


def test_delete():
    lab.addNewElement(student("Bob"))
    assert lab.deleteElement("Bob")
    assert lab.students == []


def test_missing_record():
    assert not lab.updateElement("Nobody", student("Adam"))
    assert not lab.deleteElement("Nobody")


def test_csv_roundtrip(tmp_path):
    path = tmp_path / "students.csv"
    lab.addNewElement(student("Zak"))
    lab.addNewElement(student("Bob"))
    expected = lab.students.copy()
    lab.saveToFile(path)
    lab.students.clear()
    lab.loadFromFile(path)
    assert lab.students == expected
