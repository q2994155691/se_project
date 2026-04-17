import os
import sys
import tempfile

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from storage import TaskStore


@pytest.fixture
def store():
    with tempfile.TemporaryDirectory() as d:
        yield TaskStore(os.path.join(d, "tasks.json"))


def test_empty_on_init(store):
    assert store.list_tasks() == []


def test_add_and_list(store):
    t = store.add("写报告")
    assert t["id"] == 1
    assert t["title"] == "写报告"
    assert t["done"] is False
    assert t["due_date"] is None
    assert store.list_tasks() == [t]


def test_add_rejects_empty_title(store):
    with pytest.raises(ValueError):
        store.add("   ")


def test_ids_monotonic_across_deletes(store):
    a = store.add("A")
    store.add("B")
    store.delete(a["id"])
    c = store.add("C")
    assert c["id"] == 3


def test_update_fields(store):
    t = store.add("A", due_date="2026-05-01")
    updated = store.update(t["id"], done=True, title="A2")
    assert updated["done"] is True
    assert updated["title"] == "A2"
    assert updated["due_date"] == "2026-05-01"


def test_update_ignores_unknown_field(store):
    t = store.add("A")
    updated = store.update(t["id"], hacked=True)
    assert "hacked" not in updated


def test_update_missing_raises(store):
    with pytest.raises(KeyError):
        store.update(999, done=True)


def test_delete_missing_raises(store):
    with pytest.raises(KeyError):
        store.delete(999)


def test_persistence_across_instances(tmp_path):
    path = tmp_path / "tasks.json"
    s1 = TaskStore(str(path))
    s1.add("persist me")
    s2 = TaskStore(str(path))
    assert len(s2.list_tasks()) == 1
    assert s2.list_tasks()[0]["title"] == "persist me"
