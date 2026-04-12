from typing import Any


def validate_required_fields(data: dict[str, Any], schema: dict[str, type]) -> list[str]:
    errors: list[str] = []
    for field, expected_type in schema.items():
        if field not in data:
            errors.append(f"missing field: {field}")
        elif (expected_type is int and isinstance(data[field], bool)) or not isinstance(data[field], expected_type):
            errors.append(f"invalid type for {field}: expected {expected_type.__name__}")
    return errors
