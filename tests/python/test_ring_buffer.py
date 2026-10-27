from pykit.ring_buffer import RingBuffer


def test_ring_buffer():
    rb: RingBuffer[int] = RingBuffer(3)
    for i in range(5):
        rb.push(i)
    assert rb.items() == [2, 3, 4]
    assert len(rb) == 3
def test_ring_buffer_full_and_clear():
    rb: RingBuffer[str] = RingBuffer(2)
    rb.push("a")
    assert rb.is_full is False
    rb.push("b")
    assert rb.is_full is True
    rb.clear()
    assert len(rb) == 0
