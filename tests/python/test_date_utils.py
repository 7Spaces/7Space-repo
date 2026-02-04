from datetime import datetime, timezone, timedelta
from pykit.date_utils import to_iso_utc, parse_iso


def test_iso_roundtrip():
    dt = datetime(2026, 3, 15, 12, 30, 0, tzinfo=timezone.utc)
    iso = to_iso_utc(dt)
    assert iso == "2026-03-15T12:30:00Z"
    assert parse_iso(iso) == dt


def test_offset_conversion():
    tz8 = timezone(timedelta(hours=8))
    dt = datetime(2026, 3, 15, 20, 0, 0, tzinfo=tz8)
    assert to_iso_utc(dt) == "2026-03-15T12:00:00Z"
from pykit.date_utils import format_duration


def test_format_duration():
    assert format_duration(0) == "0s"
    assert format_duration(65) == "1m 5s"
    assert format_duration(3661) == "1h 1m 1s"
