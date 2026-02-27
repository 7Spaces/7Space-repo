from pykit.file_utils import atomic_write, read_json, write_json


def test_atomic_write_and_json(tmp_path):
    p = tmp_path / "nested" / "data.json"
    write_json(p, {"name": "7space", "count": 3})
    assert read_json(p) == {"name": "7space", "count": 3}


def test_atomic_overwrite(tmp_path):
    p = tmp_path / "note.txt"
    atomic_write(p, "v1")
    atomic_write(p, "v2")
    assert p.read_text(encoding="utf-8") == "v2"
