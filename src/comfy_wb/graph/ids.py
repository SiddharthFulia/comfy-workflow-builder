from __future__ import annotations


class IdAllocator:
    """Monotonic, unique string IDs (`"1"`, `"2"`, ...) for ComfyUI nodes."""

    def __init__(self, start: int = 1) -> None:
        if start < 1:
            raise ValueError("ComfyUI node IDs must be >= 1")
        self._next = start

    def next(self) -> str:
        """Return the next unused id as a string."""
        nid = str(self._next)
        self._next += 1
        return nid

    def peek(self) -> str:
        """Peek the next id without consuming it."""
        return str(self._next)

    def reset(self, start: int = 1) -> None:
        """Reset the allocator."""
        if start < 1:
            raise ValueError("ComfyUI node IDs must be >= 1")
        self._next = start
