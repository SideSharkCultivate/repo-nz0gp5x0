"""Comprehensive tests for the Queue module."""

import pytest

from src.models.queue import Queue


class TestQueueInit:
    def test_empty_queue(self):
        q = Queue()
        assert q.is_empty()
        assert q.size() == 0
        assert len(q) == 0

    def test_queue_with_max_size(self):
        q = Queue(max_size=5)
        assert q.is_empty()
        assert not q.is_full()

    def test_queue_negative_max_size(self):
        with pytest.raises(ValueError):
            Queue(max_size=-1)

    def test_queue_zero_max_size(self):
        q = Queue(max_size=0)
        assert q.is_full()


class TestQueueEnqueue:
    def test_enqueue_single(self):
        q = Queue()
        q.enqueue(1)
        assert q.size() == 1
        assert not q.is_empty()

    def test_enqueue_multiple(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert q.size() == 3
        assert q.to_list() == [1, 2, 3]

    def test_enqueue_full_queue(self):
        q = Queue(max_size=2)
        q.enqueue(1)
        q.enqueue(2)
        with pytest.raises(OverflowError):
            q.enqueue(3)

    def test_enqueue_various_types(self):
        q = Queue()
        q.enqueue("hello")
        q.enqueue(42)
        q.enqueue([1, 2, 3])
        assert q.to_list() == ["hello", 42, [1, 2, 3]]


class TestQueueDequeue:
    def test_dequeue_single(self):
        q = Queue()
        q.enqueue(1)
        assert q.dequeue() == 1
        assert q.is_empty()

    def test_dequeue_maintains_order(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert q.dequeue() == 1
        assert q.dequeue() == 2
        assert q.dequeue() == 3

    def test_dequeue_empty_queue(self):
        q = Queue()
        with pytest.raises(IndexError):
            q.dequeue()

    def test_dequeue_then_enqueue(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.dequeue()
        q.enqueue(3)
        assert q.to_list() == [2, 3]


class TestQueueFrontRear:
    def test_front(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert q.front() == 1

    def test_rear(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert q.rear() == 3

    def test_front_empty_queue(self):
        q = Queue()
        with pytest.raises(IndexError):
            q.front()

    def test_rear_empty_queue(self):
        q = Queue()
        with pytest.raises(IndexError):
            q.rear()

    def test_front_does_not_remove(self):
        q = Queue()
        q.enqueue(1)
        q.front()
        assert q.size() == 1


class TestQueueIsFull:
    def test_is_full_no_max(self):
        q = Queue()
        q.enqueue(1)
        assert not q.is_full()

    def test_is_full_at_capacity(self):
        q = Queue(max_size=2)
        q.enqueue(1)
        q.enqueue(2)
        assert q.is_full()

    def test_is_full_below_capacity(self):
        q = Queue(max_size=3)
        q.enqueue(1)
        assert not q.is_full()


class TestQueueClear:
    def test_clear(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        q.clear()
        assert q.is_empty()
        assert q.size() == 0
        assert q.to_list() == []

    def test_clear_empty_queue(self):
        q = Queue()
        q.clear()
        assert q.is_empty()


class TestQueueContains:
    def test_contains_existing(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert 1 in q
        assert 2 in q

    def test_contains_not_existing(self):
        q = Queue()
        q.enqueue(1)
        assert 99 not in q

    def test_contains_empty(self):
        q = Queue()
        assert 1 not in q


class TestQueueRepr:
    def test_repr_empty(self):
        q = Queue()
        assert repr(q) == "Queue([])"

    def test_repr_with_elements(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert repr(q) == "Queue([1, 2])"
