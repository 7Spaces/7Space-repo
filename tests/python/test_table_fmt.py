from pykit.table_fmt import format_table


def test_format_table():
    out = format_table(["Name", "Score"], [["Alice", 95], ["Bob", 88]])
    lines = out.splitlines()
    assert len(lines) == 4
    assert "| Alice | 95    |" in lines[2]
