from scripts.log_analyzer import summarize_log


def test_summarize_log(tmp_path):
    p = tmp_path / "app.log"
    p.write_text("INFO started\nWARN slow query\nERROR failed\nINFO ok\n", encoding="utf-8")
    assert summarize_log(p) == {"INFO": 2, "WARN": 1, "ERROR": 1}
from scripts.env_diff import compare_env_files


def test_compare_env_files(tmp_path):
    a = tmp_path / ".env.a"
    b = tmp_path / ".env.b"
    a.write_text("A=1\nB=2\n", encoding="utf-8")
    b.write_text("B=3\nC=4\n", encoding="utf-8")
    assert compare_env_files(a, b) == {
        "only_left": ["A"],
        "only_right": ["C"],
        "different": ["B"],
    }
from scripts.json_fmt import format_json_file


def test_format_json_file(tmp_path):
    p = tmp_path / "raw.json"
    p.write_text('{"b":1,"a":2}', encoding="utf-8")
    out = format_json_file(p)
    assert out.startswith('{\n  "a": 2,')
from scripts.line_count import count_lines_by_ext


def test_count_lines_by_ext(tmp_path):
    (tmp_path / "a.py").write_text("x = 1\ny = 2\n", encoding="utf-8")
    (tmp_path / "b.ts").write_text("export const x = 1;\n", encoding="utf-8")
    assert count_lines_by_ext(tmp_path, {".py"}) == {".py": 2}
