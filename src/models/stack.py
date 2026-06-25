"""Stack data structure implementation."""

from typing import Any, List, Optional


class Stack:
    """A simple stack (LIFO) data structure."""

    def __init__(self, max_size: Optional[int] = None):
        """Initialize the stack with an optional maximum size."""
        if max_size is not None and max_size < 0:
            raise ValueError("max_size must be non-negative")
        self._items: List[Any] = []
        self._max_size = max_size

    def push(self, item: Any) -> None:
        """Push an item onto the stack."""
        if self._max_size is not None and len(self._items) >= self._max_size:
            raise OverflowError("Stack is full")
        self._items.append(item)

    def pop(self) -> Any:
        """Pop an item from the top of the stack."""
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._items.pop()

    def peek(self) -> Any:
        """Return the top item without removing it."""
        if self.is_empty():
            raise IndexError("Peek at empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        """Check if the stack is empty."""
        return len(self._items) == 0

    def is_full(self) -> bool:
        """Check if the stack is full."""
        if self._max_size is None:
            return False
        return len(self._items) >= self._max_size

    def size(self) -> int:
        """Return the number of items in the stack."""
        return len(self._items)

    def clear(self) -> None:
        """Remove all items from the stack."""
        self._items.clear()

    def to_list(self) -> List[Any]:
        """Return the stack contents as a list (bottom to top)."""
        return self._items.copy()

    def __repr__(self) -> str:
        """Return a string representation of the stack."""
        return f"Stack({self._items})"

    def __len__(self) -> int:
        """Return the number of items in the stack."""
        return len(self._items)

    def __contains__(self, item: Any) -> bool:
        """Check if an item is in the stack."""
        return item in self._items
