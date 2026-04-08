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
def test_metrics_avg_and_reset():
    m = MetricsRegistry()
    assert m.timing_avg_ms("missing") == 0.0
    m.timings["op"].extend([0.01, 0.03])
    assert round(m.timing_avg_ms("op"), 1) == 20.0
    m.reset()
    assert m.counters == {}
