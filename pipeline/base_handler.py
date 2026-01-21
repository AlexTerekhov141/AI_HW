"""Base Handler for Chain of Responsibility pattern."""
from abc import ABC, abstractmethod

class Handler(ABC):
    """Abstract handler. Implement `_process` in subclasses.

    The `handle` method passes the result to the next handler. A handler may
    either return a DataFrame (to continue the chain) or a final tuple (x, y).
    """
    def __init__(self, next_handler=None):
        self._next_handler = next_handler

    def set_next(self, handler):
        self._next_handler = handler
        return handler

    def handle(self, data):
        result = self._process(data)
        if self._next_handler:
            return self._next_handler.handle(result)
        return result

    @abstractmethod
    def _process(self, data):
        pass
