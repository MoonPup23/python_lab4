import pytest

from algos.structure import Queue


def test_queue():
    q = Queue()
    q.add(10)
    q.add(30)
    q.add(20)
    q.add(80)

    assert len(q) == 4
    assert bool(q) == 1
    assert q.next() == 10

    assert q.delete() == 10
    assert q.next() == 30
    assert q.delete() == 30
    assert q.next() == 20
    assert len(q) == 2

def test_error_queue():
    q = Queue()
    with pytest.raises(IndexError):
        q.delete()

    with pytest.raises(IndexError):
        q.next()
