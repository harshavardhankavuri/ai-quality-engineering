import pytest

from week02_data_types.exercises import (
    format_price,
    line_total,
    normalise_test_id,
    parse_quantity,
    type_name,
)


@pytest.mark.parametrize("text, expected", [("3", 3), (" 3 ", 3), ("0", 0), ("-2", -2)])
def test_parse_quantity(text, expected):
    result = parse_quantity(text)
    assert result == expected
    assert type(result) is int


@pytest.mark.parametrize("text", ["abc", "", "3.5"])
def test_parse_quantity_rejects_invalid_text(text):
    with pytest.raises(ValueError):
        parse_quantity(text)


@pytest.mark.parametrize(
    "value, expected",
    [(1, "int"), (1.0, "float"), ("1", "str"), (True, "bool"), (None, "NoneType")],
)
def test_type_name(value, expected):
    assert type_name(value) == expected


@pytest.mark.parametrize(
    "raw, expected", [("tc-001", "TC-001"), (" tc 001 ", "TC-001"), ("API-9", "API-9")]
)
def test_normalise_test_id(raw, expected):
    assert normalise_test_id(raw) == expected


@pytest.mark.parametrize(
    "arguments, expected",
    [
        ((2, 10.0, 10, 20), 21.6),
        ((3, 19.99, 0, 0), 59.97),
        ((1, 100.0, 100, 20), 0.0),
        ((0, 50.0, 10, 20), 0.0),
    ],
    ids=["discount-and-tax", "no-discount-or-tax", "full-discount", "zero-quantity"],
)
def test_line_total(arguments, expected):
    assert line_total(*arguments) == expected


@pytest.mark.parametrize(
    "amount, expected",
    [(1234.5, "GBP 1,234.50"), (0, "GBP 0.00"), (1000000, "GBP 1,000,000.00")],
)
def test_format_price(amount, expected):
    assert format_price(amount) == expected
