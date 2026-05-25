from packages.nexusflow_core.events import EventEnvelope, InMemoryEventBus


def test_event_bus_publish_and_drain():
    bus = InMemoryEventBus()
    event = EventEnvelope(
        event_type="lead.scored",
        tenant_id="tenant_a",
        entity_id="lead_1",
        payload={"score": 92},
    )

    bus.publish(event)

    assert bus.count() == 1
    events = bus.drain()
    assert events[0].event_type == "lead.scored"
    assert bus.count() == 0
