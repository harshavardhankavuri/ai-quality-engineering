import pytest
from pydantic import BaseModel, ValidationError

from week16_schema_validation.exercises import error_fields, missing_required, wrong_types
from week16_schema_validation.models import Address, CreateUserRequest, UserResponse, to_payload

SCHEMA = {"required": ["name", "id"], "properties": {
    "id": {"type": "integer"}, "name": {"type": "string"},
    "score": {"type": "number"}, "active": {"type": "boolean"}}}
VALID = {"name": "Asha", "age": 30, "address": {"city": "Leeds"}}


def test_missing_required():
    assert missing_required(SCHEMA, {}) == ["id", "name"]
    assert missing_required({}, {}) == []


def test_wrong_types():
    assert wrong_types(SCHEMA, {"id": 1, "name": "A", "score": 1, "active": True, "extra": 1}) == []
    assert wrong_types(SCHEMA, {"id": True, "name": 5, "score": "1", "active": 1}) == [
        "active", "id", "name", "score"]


def test_error_fields():
    class City(BaseModel):
        city: str

    class Person(BaseModel):
        name: str
        address: City

    with pytest.raises(ValidationError) as caught:
        Person.model_validate({"address": {}})
    assert error_fields(caught.value) == ["name", "address.city"]


def test_valid_request_uses_defaults():
    user = CreateUserRequest.model_validate({**VALID, "name": "  Asha "})
    assert (user.name, user.role, user.address.postcode) == ("Asha", "viewer", None)


@pytest.mark.parametrize("age", [18, 120])
def test_age_boundaries_accepted(age):
    assert CreateUserRequest.model_validate({**VALID, "age": age}).age == age


@pytest.mark.parametrize("field, value", [
    ("name", "   "), ("name", "x" * 101), ("age", 17), ("age", 121), ("age", "30"),
    ("role", "owner"), ("address", "Leeds"), ("is_admin", True),
])
def test_invalid_request_names_the_field(field, value):
    with pytest.raises(ValidationError) as caught:
        CreateUserRequest.model_validate({**VALID, field: value})
    assert [item["loc"][0] for item in caught.value.errors()] == [field]


@pytest.mark.parametrize("field", ["name", "age", "address"])
def test_required_fields(field):
    with pytest.raises(ValidationError):
        CreateUserRequest.model_validate({k: v for k, v in VALID.items() if k != field})


def test_nested_error():
    with pytest.raises(ValidationError) as caught:
        CreateUserRequest.model_validate({**VALID, "address": {"city": ""}})
    assert caught.value.errors()[0]["loc"] == ("address", "city")


def test_response_ignores_new_fields_but_checks_id():
    data = {"id": 1, "name": "Asha", "address": {"city": "Leeds"}, "created": "today"}
    assert not hasattr(UserResponse.model_validate(data), "created")
    with pytest.raises(ValidationError):
        UserResponse.model_validate({**data, "id": 0})


def test_to_payload():
    assert to_payload(Address(city="Leeds")) == {"city": "Leeds"}
