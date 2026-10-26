from pykit.ring_buffer import RingBuffer


def test_ring_buffer():
    rb: RingBuffer[int] = RingBuffer(3)
    for i in range(5):
        rb.push(i)
    assert rb.items() == [2, 3, 4]
    assert len(rb) == 3
