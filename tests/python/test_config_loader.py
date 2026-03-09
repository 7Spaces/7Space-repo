from pykit.config_loader import load_env_file, get_env_bool


def test_load_env_file(tmp_path):
    env_p = tmp_path / ".env"
    env_p.write_text('# comment\nPORT=8080\nHOST="127.0.0.1"\n', encoding="utf-8")
    assert load_env_file(env_p) == {"PORT": "8080", "HOST": "127.0.0.1"}


def test_get_env_bool(monkeypatch):
    monkeypatch.setenv("DEBUG_MODE", "true")
    assert get_env_bool("DEBUG_MODE") is True
    assert get_env_bool("UNSET_KEY", False) is False
