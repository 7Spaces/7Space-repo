from pykit.metrics import MetricsRegistry


def test_metrics_counter_and_timer():
    m = MetricsRegistry()
    m.inc("requests")
    m.inc("requests", 2)
    with m.timer("db_query"):
        _ = sum(range(100))
    assert m.counters["requests"] == 3
    assert len(m.timings["db_query"]) == 1
    assert m.timings["db_query"][0] >= 0.0
