from pykit.cli_progress import format_progress


def test_format_progress():
    assert format_progress(5, 10, width=10) == "[#####-----]  50% (5/10)"
    assert format_progress(10, 10, width=10) == "[##########] 100% (10/10)"
