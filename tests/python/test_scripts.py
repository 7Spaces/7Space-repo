from scripts.log_analyzer import summarize_log


def test_summarize_log(tmp_path):
    p = tmp_path / "app.log"
    p.write_text("INFO started\nWARN slow query\nERROR failed\nINFO ok\n", encoding="utf-8")
    assert summarize_log(p) == {"INFO": 2, "WARN": 1, "ERROR": 1}
