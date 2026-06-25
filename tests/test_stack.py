"""Comprehensive tests for the Stack module."""

import pytest

from src.models.stack import Stack


class TestStackInit:
    def test_empty_stack(self):
        s = Stack()
        assert s.is_empty()
        assert s.size() == 0
        assert len(s) == 0

    def test_stack_with_max_size(self):
        s = Stack(max_size=5)
        assert s.is_empty()
        assert not s.is_full()

    def test_stack_negative_max_size(self):
        with pytest.raises(ValueError):
            Stack(max_size=-1)

    def test_stack_zero_max_size(self):
        s = Stack(max_size=0)
        assert s.is_full()


class TestStackPush:
    def test_push_single(self):
        s = Stack()
        s.push(1)
        assert s.size() == 1
        assert not s.is_empty()

    def test_push_multiple(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.push(3)
        assert s.size() == 3
        assert s.to_list() == [1, 2, 3]

    def test_push_full_stack(self):
        s = Stack(max_size=2)
        s.push(1)
        s.push(2)
        with pytest.raises(OverflowError):
            s.push(3)

    def test_push_various_types(self):
        s = Stack()
        s.push("hello")
        s.push(42)
        s.push([1, 2])
        assert s.to_list() == ["hello", 42, [1, 2]]


class TestStackPop:
    def test_pop_single(self):
        s = Stack()
        s.push(1)
        assert s.pop() == 1
        assert s.is_empty()

    def test_pop_lifo_order(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.push(3)
        assert s.pop() == 3
        assert s.pop() == 2
        assert s.pop() == 1

    def test_pop_empty_stack(self):
        s = Stack()
        with pytest.raises(IndexError):
            s.pop()

    def test_pop_then_push(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.pop()
        s.push(3)
        assert s.to_list() == [1, 3]


class TestStackPeek:
    def test_peek(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert s.peek() == 2

    def test_peek_does_not_remove(self):
        s = Stack()
        s.push(1)
        s.peek()
        assert s.size() == 1

    def test_peek_empty_stack(self):
        s = Stack()
        with pytest.raises(IndexError):
            s.peek()


class TestStackIsFull:
    def test_is_full_no_max(self):
        s = Stack()
        s.push(1)
        assert not s.is_full()

    def test_is_full_at_capacity(self):
        s = Stack(max_size=2)
        s.push(1)
        s.push(2)
        assert s.is_full()

    def test_is_full_below_capacity(self):
        s = Stack(max_size=3)
        s.push(1)
        assert not s.is_full()


class TestStackClear:
    def test_clear(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.push(3)
        s.clear()
        assert s.is_empty()
        assert s.size() == 0
        assert s.to_list() == []

    def test_clear_empty_stack(self):
        s = Stack()
        s.clear()
        assert s.is_empty()


class TestStackContains:
    def test_contains_existing(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert 1 in s
        assert 2 in s

    def test_contains_not_existing(self):
        s = Stack()
        s.push(1)
        assert 99 not in s

    def test_contains_empty(self):
        s = Stack()
        assert 1 not in s


class TestStackRepr:
    def test_repr_empty(self):
        s = Stack()
        assert repr(s) == "Stack([])"

    def test_repr_with_elements(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert repr(s) == "Stack([1, 2])"
