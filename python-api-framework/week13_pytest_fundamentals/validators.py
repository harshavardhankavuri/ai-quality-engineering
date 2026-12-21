"""Code under test for week 13. It is correct: do not edit it."""


def is_valid_test_id(text):
    """Return True for "TC-" followed by exactly three digits, such as "TC-001"."""
    return len(text) == 6 and text.startswith("TC-") and text[3:].isdigit()


def clean_name(name):
    """Trim a name and collapse repeated spaces. An empty name raises ValueError."""
    cleaned = " ".join(name.split())
    if not cleaned:
        raise ValueError("name must not be empty")
    return cleaned


def percent(part, total):
    """Return part / total as a percentage to 1 decimal place, or 0.0 if total is 0.

    Negative values, or a part greater than the total, raise ValueError.
    """
    if part < 0 or total < 0 or part > total:
        raise ValueError("need 0 <= part <= total")
    if total == 0:
        return 0.0
    return round(part / total * 100, 1)


def grade(pass_rate):
    """Return "GREEN" for 95 or more, "AMBER" for 80 or more, otherwise "RED"."""
    if pass_rate >= 95:
        return "GREEN"
    if pass_rate >= 80:
        return "AMBER"
    return "RED"
