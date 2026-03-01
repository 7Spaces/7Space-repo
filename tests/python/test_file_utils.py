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
from pykit.file_utils import file_sha256


def test_sha256(tmp_path):
    p = tmp_path / "a.bin"
    p.write_bytes(b"abc")
    assert file_sha256(p) == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
