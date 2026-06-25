"""Comprehensive tests for the LinkedList module."""

import pytest

from src.models.linked_list import LinkedList, Node


class TestNode:
    def test_node_creation(self):
        node = Node(42)
        assert node.data == 42
        assert node.next is None

    def test_node_with_next(self):
        second = Node(2)
        first = Node(1, second)
        assert first.data == 1
        assert first.next is second
        assert first.next.data == 2


class TestLinkedListInit:
    def test_empty_list(self):
        ll = LinkedList()
        assert ll.is_empty()
        assert len(ll) == 0
        assert ll.to_list() == []

    def test_repr_empty(self):
        ll = LinkedList()
        assert repr(ll) == "LinkedList([])"


class TestLinkedListAppend:
    def test_append_to_empty(self):
        ll = LinkedList()
        ll.append(1)
        assert ll.to_list() == [1]
        assert len(ll) == 1

    def test_append_multiple(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.to_list() == [1, 2, 3]
        assert len(ll) == 3

    def test_append_various_types(self):
        ll = LinkedList()
        ll.append("hello")
        ll.append(42)
        ll.append(None)
        assert ll.to_list() == ["hello", 42, None]


class TestLinkedListPrepend:
    def test_prepend_to_empty(self):
        ll = LinkedList()
        ll.prepend(1)
        assert ll.to_list() == [1]

    def test_prepend_multiple(self):
        ll = LinkedList()
        ll.prepend(3)
        ll.prepend(2)
        ll.prepend(1)
        assert ll.to_list() == [1, 2, 3]


class TestLinkedListInsertAt:
    def test_insert_at_beginning(self):
        ll = LinkedList()
        ll.append(2)
        ll.append(3)
        ll.insert_at(0, 1)
        assert ll.to_list() == [1, 2, 3]

    def test_insert_at_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(3)
        ll.insert_at(1, 2)
        assert ll.to_list() == [1, 2, 3]

    def test_insert_at_end(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.insert_at(2, 3)
        assert ll.to_list() == [1, 2, 3]

    def test_insert_at_negative_index(self):
        ll = LinkedList()
        with pytest.raises(IndexError):
            ll.insert_at(-1, 1)

    def test_insert_at_out_of_range(self):
        ll = LinkedList()
        ll.append(1)
        with pytest.raises(IndexError):
            ll.insert_at(5, 2)


class TestLinkedListRemove:
    def test_remove_from_empty(self):
        ll = LinkedList()
        assert ll.remove(1) is False

    def test_remove_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.remove(1) is True
        assert ll.to_list() == [2, 3]

    def test_remove_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.remove(2) is True
        assert ll.to_list() == [1, 3]

    def test_remove_tail(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.remove(3) is True
        assert ll.to_list() == [1, 2]

    def test_remove_not_found(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert ll.remove(99) is False
        assert ll.to_list() == [1, 2]

    def test_remove_first_occurrence_only(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(1)
        assert ll.remove(1) is True
        assert ll.to_list() == [2, 1]


class TestLinkedListRemoveAt:
    def test_remove_at_beginning(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.remove_at(0) == 1
        assert ll.to_list() == [2, 3]

    def test_remove_at_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.remove_at(1) == 2
        assert ll.to_list() == [1, 3]

    def test_remove_at_end(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.remove_at(2) == 3
        assert ll.to_list() == [1, 2]

    def test_remove_at_negative_index(self):
        ll = LinkedList()
        ll.append(1)
        with pytest.raises(IndexError):
            ll.remove_at(-1)

    def test_remove_at_out_of_range(self):
        ll = LinkedList()
        ll.append(1)
        with pytest.raises(IndexError):
            ll.remove_at(5)


class TestLinkedListGet:
    def test_get_first(self):
        ll = LinkedList()
        ll.append(10)
        ll.append(20)
        ll.append(30)
        assert ll.get(0) == 10

    def test_get_middle(self):
        ll = LinkedList()
        ll.append(10)
        ll.append(20)
        ll.append(30)
        assert ll.get(1) == 20

    def test_get_last(self):
        ll = LinkedList()
        ll.append(10)
        ll.append(20)
        ll.append(30)
        assert ll.get(2) == 30

    def test_get_out_of_range(self):
        ll = LinkedList()
        ll.append(1)
        with pytest.raises(IndexError):
            ll.get(5)

    def test_get_negative_index(self):
        ll = LinkedList()
        ll.append(1)
        with pytest.raises(IndexError):
            ll.get(-1)


class TestLinkedListFind:
    def test_find_existing(self):
        ll = LinkedList()
        ll.append(10)
        ll.append(20)
        ll.append(30)
        assert ll.find(20) == 1

    def test_find_first_element(self):
        ll = LinkedList()
        ll.append(10)
        ll.append(20)
        assert ll.find(10) == 0

    def test_find_not_existing(self):
        ll = LinkedList()
        ll.append(10)
        ll.append(20)
        assert ll.find(99) == -1

    def test_find_in_empty_list(self):
        ll = LinkedList()
        assert ll.find(1) == -1


class TestLinkedListReverse:
    def test_reverse_multiple_elements(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.reverse()
        assert ll.to_list() == [3, 2, 1]

    def test_reverse_single_element(self):
        ll = LinkedList()
        ll.append(1)
        ll.reverse()
        assert ll.to_list() == [1]

    def test_reverse_empty(self):
        ll = LinkedList()
        ll.reverse()
        assert ll.to_list() == []


class TestLinkedListContains:
    def test_contains_existing(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert 1 in ll
        assert 2 in ll

    def test_contains_not_existing(self):
        ll = LinkedList()
        ll.append(1)
        assert 99 not in ll

    def test_contains_empty(self):
        ll = LinkedList()
        assert 1 not in ll


class TestLinkedListRepr:
    def test_repr_with_elements(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert repr(ll) == "LinkedList([1, 2])"
