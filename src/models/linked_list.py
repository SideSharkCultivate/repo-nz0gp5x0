"""Singly linked list data structure implementation."""

from typing import Any, Optional


class Node:
    """A node in the linked list."""

    def __init__(self, data: Any, next_node: Optional["Node"] = None):
        self.data = data
        self.next = next_node


class LinkedList:
    """A singly linked list data structure."""

    def __init__(self):
        """Initialize an empty linked list."""
        self._head: Optional[Node] = None
        self._size: int = 0

    def append(self, data: Any) -> None:
        """Add an element to the end of the list."""
        new_node = Node(data)
        if self._head is None:
            self._head = new_node
        else:
            current = self._head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self._size += 1

    def prepend(self, data: Any) -> None:
        """Add an element to the beginning of the list."""
        new_node = Node(data, self._head)
        self._head = new_node
        self._size += 1

    def insert_at(self, index: int, data: Any) -> None:
        """Insert an element at a specific index."""
        if index < 0 or index > self._size:
            raise IndexError("Index out of range")
        if index == 0:
            self.prepend(data)
            return
        current = self._head
        for _ in range(index - 1):
            current = current.next
        new_node = Node(data, current.next)
        current.next = new_node
        self._size += 1

    def remove(self, data: Any) -> bool:
        """Remove the first occurrence of data. Returns True if found."""
        if self._head is None:
            return False
        if self._head.data == data:
            self._head = self._head.next
            self._size -= 1
            return True
        current = self._head
        while current.next is not None:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        return False

    def remove_at(self, index: int) -> Any:
        """Remove and return the element at a specific index."""
        if index < 0 or index >= self._size:
            raise IndexError("Index out of range")
        if index == 0:
            data = self._head.data
            self._head = self._head.next
            self._size -= 1
            return data
        current = self._head
        for _ in range(index - 1):
            current = current.next
        data = current.next.data
        current.next = current.next.next
        self._size -= 1
        return data

    def get(self, index: int) -> Any:
        """Get the element at a specific index."""
        if index < 0 or index >= self._size:
            raise IndexError("Index out of range")
        current = self._head
        for _ in range(index):
            current = current.next
        return current.data

    def find(self, data: Any) -> int:
        """Find the index of the first occurrence of data. Returns -1 if not found."""
        current = self._head
        index = 0
        while current is not None:
            if current.data == data:
                return index
            current = current.next
            index += 1
        return -1

    def reverse(self) -> None:
        """Reverse the linked list in place."""
        prev = None
        current = self._head
        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self._head = prev

    def to_list(self) -> list:
        """Convert the linked list to a Python list."""
        result = []
        current = self._head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    def is_empty(self) -> bool:
        """Check if the list is empty."""
        return self._size == 0

    def __len__(self) -> int:
        """Return the number of elements in the list."""
        return self._size

    def __repr__(self) -> str:
        """Return a string representation of the linked list."""
        return f"LinkedList({self.to_list()})"

    def __contains__(self, data: Any) -> bool:
        """Check if data is in the linked list."""
        return self.find(data) != -1
