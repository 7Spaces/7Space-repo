from pykit.event_bus import EventBus


def test_event_bus_pub_sub():
    bus = EventBus()
    received = []
    bus.subscribe("user.created", lambda p: received.append(p))
    count = bus.publish("user.created", {"id": 1})
    assert count == 1
    assert received == [{"id": 1}]
def test_event_bus_unsubscribe():
    bus = EventBus()
    calls = []
    fn = lambda x: calls.append(x)
    bus.subscribe("ping", fn)
    assert bus.unsubscribe("ping", fn) is True
    assert bus.publish("ping", 1) == 0
    assert calls == []
