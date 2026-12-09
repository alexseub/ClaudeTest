import pytest

from todo.store import TaskStore


@pytest.fixture
def store(tmp_path):
    return TaskStore(tmp_path / "tasks.json")


def test_empty_store_has_no_tasks(store):
    assert store.load() == []


def test_add_assigns_incrementing_ids_and_persists(store, tmp_path):
    a = store.add("Milch kaufen")
    b = store.add("  Code review  ")
    assert (a.id, b.id) == (1, 2)
    assert b.title == "Code review"
    reloaded = TaskStore(tmp_path / "tasks.json").load()
    assert [t.title for t in reloaded] == ["Milch kaufen", "Code review"]


def test_add_rejects_empty_title(store):
    with pytest.raises(ValueError):
        store.add("   ")


def test_complete_and_clear_done(store):
    store.add("a")
    store.add("b")
    store.complete(1)
    assert [t.done for t in store.load()] == [True, False]
    assert store.clear_done() == 1
    assert [t.title for t in store.load()] == ["b"]


def test_ids_not_reused_after_remove_of_middle(store):
    store.add("a")
    store.add("b")
    store.add("c")
    store.remove(2)
    assert store.add("d").id == 4


def test_unknown_id_raises(store):
    with pytest.raises(KeyError):
        store.complete(42)
    with pytest.raises(KeyError):
        store.remove(42)
