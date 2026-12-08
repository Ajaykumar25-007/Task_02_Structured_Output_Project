import pytest
from pydantic import ValidationError
from main import StudentProfile, validate_json

def test_valid_json_is_accepted():
    raw = '{"name":"Ajay","age":21,"course":"Computer Science","skills":["Python"],"student_status":"college"}'
    result = validate_json(raw)
    assert isinstance(result, StudentProfile)
    assert result.age == 21

def test_wrong_type_is_rejected():
    raw = '{"name":"Ajay","age":"twenty one","course":"Computer Science","skills":["Python"],"student_status":"college"}'
    with pytest.raises(ValidationError):
        validate_json(raw)

def test_missing_field_is_rejected():
    raw = '{"name":"Ajay","age":21,"course":"Computer Science","skills":["Python"]}'
    with pytest.raises(ValidationError):
        validate_json(raw)

def test_invalid_json_is_rejected():
    with pytest.raises(ValueError):
        validate_json('this is not JSON')
