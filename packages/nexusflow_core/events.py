from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict
from uuid import uuid4


@dataclass(frozen=True)
class EventEnvelope:
    event_type: str
    tenant_id: str
    entity_id: str
    payload: Dict[str, Any]
    correlation_id: str = field(default_factory=lambda: str(uuid4()))
    occurred_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

    def to_dict(self) -> Dict[str, Any]:
        return {
            "event_type": self.event_type,
            "tenant_id": self.tenant_id,
            "entity_id": self.entity_id,
            "payload": self.payload,
            "correlation_id": self.correlation_id,
            "occurred_at": self.occurred_at,
        }


class InMemoryEventBus:
    """Simple local event bus.

    Replace with Kafka, SQS, EventBridge, or Redis Streams for production use.
    """

    def __init__(self) -> None:
        self._events: list[EventEnvelope] = []

    def publish(self, event: EventEnvelope) -> None:
        self._events.append(event)

    def drain(self) -> list[EventEnvelope]:
        events = list(self._events)
        self._events.clear()
        return events

    def count(self) -> int:
        return len(self._events)
