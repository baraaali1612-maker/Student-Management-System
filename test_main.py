import pytest
from main import (
    add_student,
    delete_student,
    search_student,
    display_students,
    students
)

@pytest.fixture(autouse=True)
def reset_students():
    students.clear()


def test_add_student():
    result = add_student("Ahmed", "101")
    assert result == "Student added successfully"


def test_add_empty_student():
    result = add_student("", "102")
    assert result == "Invalid data"


def test_search_student():
    add_student("Sara", "103")
    result = search_student("103")
    assert result["name"] == "Sara"


def test_delete_student():
    add_student("Ali", "104")
    result = delete_student("104")
    assert result == "Student deleted successfully"


def test_search_missing_student():
    result = search_student("999")
    assert result is None
