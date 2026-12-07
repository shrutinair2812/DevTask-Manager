import pytest

from app.task_manager import add_task, complete_task, get_tasks


def test_add_task():
    tasks = []

    task = add_task(tasks, "Learn Python")

    assert task["id"] == 1
    assert task["title"] == "Learn Python"
    assert task["completed"] is False
    assert len(tasks) == 1


def test_add_task_removes_extra_spaces():
    tasks = []

    task = add_task(tasks, "  Learn Python  ")

    assert task["title"] == "Learn Python"


def test_add_task_rejects_empty_title():
    tasks = []

    with pytest.raises(ValueError, match="Task title cannot be empty."):
        add_task(tasks, "   ")


def test_get_tasks():
    tasks = []

    add_task(tasks, "Learn Python")
    add_task(tasks, "Learn GitHub Actions")

    result = get_tasks(tasks)

    assert len(result) == 2
    assert result[0]["title"] == "Learn Python"
    assert result[1]["title"] == "Learn GitHub Actions"


def test_complete_task():
    tasks = []

    task = add_task(tasks, "Learn GitHub Actions")

    completed_task = complete_task(tasks, task["id"])

    assert completed_task["completed"] is True
    assert completed_task["title"] == "Learn GitHub Actions"


def test_complete_task_with_invalid_id():
    tasks = []

    add_task(tasks, "Learn Python")

    with pytest.raises(ValueError, match="Task not found."):
        complete_task(tasks, 999)


def test_complete_already_completed_task():
    tasks = []

    task = add_task(tasks, "Learn Python")

    complete_task(tasks, task["id"])
    completed_task = complete_task(tasks, task["id"])

    assert completed_task["completed"] is True