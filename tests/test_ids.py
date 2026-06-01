import pytest

from comfy_wb.graph.ids import IdAllocator


def test_monotonic_starts_at_1():
    a = IdAllocator()
    assert a.next() == "1"
    assert a.next() == "2"
    assert a.next() == "3"


def test_peek_does_not_consume():
    a = IdAllocator()
    assert a.peek() == "1"
    assert a.peek() == "1"
    assert a.next() == "1"
    assert a.peek() == "2"


def test_reset():
    a = IdAllocator()
    a.next()
    a.next()
    a.reset()
    assert a.next() == "1"


def test_custom_start():
    a = IdAllocator(start=100)
    assert a.next() == "100"
    assert a.next() == "101"


def test_invalid_start():
    with pytest.raises(ValueError):
        IdAllocator(start=0)
    with pytest.raises(ValueError):
        IdAllocator(start=-5)


def test_ids_are_strings():
    a = IdAllocator()
    for _ in range(10):
        assert isinstance(a.next(), str)
