from pykit.json_schema import validate_required_fields


def test_validate_required_fields():
    schema = {"name": str, "age": int}
    assert validate_required_fields({"name": "Jio", "age": 25}, schema) == []
    errs = validate_required_fields({"name": "Jio"}, schema)
    assert errs == ["missing field: age"]
def test_bool_not_int():
    errs = validate_required_fields({"age": True}, {"age": int})
    assert len(errs) == 1
