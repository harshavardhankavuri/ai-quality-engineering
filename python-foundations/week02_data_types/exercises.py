"""Week 2 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week02.py
"""


def parse_quantity(text):
    """Convert text typed by a user into an int.

    parse_quantity(" 3 ") -> 3
    Text that is not a whole number, such as "3.5" or "abc", raises ValueError.
    """
    return int(text.strip())


def type_name(value):
    """Return the name of the value's type as a string.

    type_name(3.0) -> "float"      type_name(None) -> "NoneType"
    """
    return type(value).__name__


def normalise_test_id(raw):
    """Tidy a test ID: trim the ends, use upper case, turn inner spaces into hyphens.

    normalise_test_id(" tc 001 ") -> "TC-001"
    """
    return str(raw).strip().upper().replace(' ','-')


def line_total(quantity, unit_price, discount_percent, tax_percent):
    """Return the order total rounded to 2 decimal places.

    Apply the discount first, then add tax to the discounted amount.
    line_total(2, 10.0, 10, 20) -> 21.6
    """
    subtotal = int(quantity) * float(unit_price);
    discount = subtotal * (float(discount_percent)/100)
    afterDiscount  = subtotal - discount;
    tax = (subtotal - discount) * (float(tax_percent)/100)

    return round(afterDiscount+tax, 2)


def format_price(amount):
    """Format an amount with a currency code, thousands separator and 2 decimals.

    format_price(1234.5) -> "GBP 1,234.50"
    """
    return f"GBP {float(amount):,.2f}"
