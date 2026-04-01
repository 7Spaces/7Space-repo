from collections import defaultdict
from typing import Any, Callable


class EventBus:
    def __init__(self) -> None:
        self._handlers: dict[str, list[Callable[[Any], None]]] = defaultdict(list)

    def subscribe(self, event: str, handler: Callable[[Any], None]) -> None:
        if handler not in self._handlers[event]:
            self._handlers[event].append(handler)

    def publish(self, event: str, payload: Any = None) -> int:
        handlers = list(self._handlers.get(event, ()))
        for h in handlers:
            h(payload)
        return len(handlers)
    def unsubscribe(self, event: str, handler: Callable[[Any], None]) -> bool:
        handlers = self._handlers.get(event)
        if not handlers or handler not in handlers:
            return False
        handlers.remove(handler)
        return True
