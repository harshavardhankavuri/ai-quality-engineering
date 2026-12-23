"""Week 4 exercises. Replace each `raise NotImplementedError` with your code.

Check your work:
    python -m pytest checks/test_week04.py
"""


def status_family(status_code):
    """Return the family of an HTTP status code.

    200-299 "SUCCESS", 300-399 "REDIRECT", 400-499 "CLIENT_ERROR",
    500-599 "SERVER_ERROR", anything else "UNKNOWN".
    """
    status = "UNKNOWN"

    if(200<=status_code<=299 ):
        status = 'SUCCESS'
    elif(300<=status_code<=399 ):
        status = 'REDIRECT'
    elif(400<=status_code<=499 ):
        status = 'CLIENT_ERROR'
    elif(500<=status_code<=599 ):
        status = 'SERVER_ERROR'
    return status


def display_name(name):
    """Return the name without surrounding spaces, or "unnamed test".

    None, "" and "   " all count as missing.
    """
    text = "unnamed test"
   
    if(name and name.strip()):
        text = name.strip()

    return text


def release_decision(critical_failures, pass_rate):
    """Return "GO", "REVIEW" or "NO-GO".

    NO-GO:  any critical failure, or a pass rate below 90
    GO:     no critical failures and a pass rate of 98 or more
    REVIEW: everything else
    """
    if(critical_failures ==0 and pass_rate>=98):
        return 'GO'
    elif(critical_failures>0 or pass_rate<90):
        return 'NO-GO'
    else:
        return "REVIEW"


def login_outcome(user_exists, password_correct, locked):
    """Return the expected outcome of a login attempt.

    Unknown user -> "INVALID"    Locked user (any password) -> "LOCKED"
    Wrong password -> "INVALID"  Otherwise -> "SUCCESS"
    """
    if not user_exists:
        return "INVALID"
    if locked:
        return "LOCKED"
    if not password_correct:
        return "INVALID"
    return "SUCCESS"
