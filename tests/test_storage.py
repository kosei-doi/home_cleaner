from datetime import date

from home_cleaner.storage import add_task, list_tasks, complete_task, delete_task


def test_add_and_list_tasks(tmp_path, monkeypatch):
    # Redirect DB path to temp directory
    monkeypatch.setenv("HOME", str(tmp_path))

    t = add_task(title="Mop kitchen", room="kitchen", due_date=date(2025, 1, 1), notes=None)
    tasks = list_tasks()

    assert len(tasks) == 1
    assert tasks[0].title == "Mop kitchen"
    assert tasks[0].room == "kitchen"
    assert tasks[0].due_date == date(2025, 1, 1)
    assert tasks[0].completed is False

    # Complete
    completed = complete_task(t.id)
    assert completed.completed is True

    # Delete
    delete_task(t.id)
    assert list(list_tasks()) == []
