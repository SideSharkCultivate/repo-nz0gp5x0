"""Queue data structure implementation."""

from collections import deque
from typing import Any, List, Optional


class Queue:
    """A simple queue (FIFO) data structure."""

    def __init__(self, max_size: Optional[int] = None):
        """Initialize the queue with an optional maximum size."""
        if max_size is not None and max_size < 0:
            raise ValueError("max_size must be non-negative")
        self._items: deque = deque()
        self._max_size = max_size

    def enqueue(self, item: Any) -> None:
        """Add an item to the back of the queue."""
        if self._max_size is not None and len(self._items) >= self._max_size:
            raise OverflowError("Queue is full")
        self._items.append(item)

    def dequeue(self) -> Any:
        """Remove and return the item at the front of the queue."""
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self._items.popleft()

    def front(self) -> Any:
        """Return the front item without removing it."""
        if self.is_empty():
            raise IndexError("Front of empty queue")
        return self._items[0]

    def rear(self) -> Any:
        """Return the rear item without removing it."""
        if self.is_empty():
            raise IndexError("Rear of empty queue")
        return self._items[-1]

    def is_empty(self) -> bool:
        """Check if the queue is empty."""
        return len(self._items) == 0

    def is_full(self) -> bool:
        """Check if the queue is full."""
        if self._max_size is None:
            return False
        return len(self._items) >= self._max_size

    def size(self) -> int:
        """Return the number of items in the queue."""
        return len(self._items)

    def clear(self) -> None:
        """Remove all items from the queue."""
        self._items.clear()

    def to_list(self) -> List[Any]:
        """Return the queue contents as a list (front to back)."""
        return list(self._items)

    def __repr__(self) -> str:
        """Return a string representation of the queue."""
        return f"Queue({list(self._items)})"

    def __len__(self) -> int:
        """Return the number of items in the queue."""
        return len(self._items)

    def __contains__(self, item: Any) -> bool:
        """Check if an item is in the queue."""
        return item in self._items
