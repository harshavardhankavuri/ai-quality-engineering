"""Week 69 assignment: an evidence-based go or no-go decision.

A release is a dictionary:
    "versions":  {"code": ..., "model": ..., "prompt": ..., "corpus": ...}
    "evidence":  {suite: {"passed": bool, "versions": {...}, "report": link}}
    "risks":     [{"id", "level", "status", "owner"}], where level is "critical", "high",
                 "medium" or "low", and status is "open", "mitigated" or "accepted"
    "rollback":  {"target": version, "owner": name, "tested": bool}

Check your work:
    python -m pytest checks/test_week69.py
"""

try:
    from week69_release_readiness.exercises import stale_evidence
except ModuleNotFoundError:  # when this file is run directly
    from exercises import stale_evidence

REQUIRED_SUITES = ("regression", "security", "performance")


def check_evidence(release):
    """Return the reasons to block release that come from the evidence, naming the suite.

    For each of REQUIRED_SUITES: it is missing, it did not pass, it tested other versions
    (see stale_evidence), or it has no report link.
    """
    raise NotImplementedError


def check_risks(release):
    """Return the reasons to block release that come from the risks, naming the risk ID.

    A critical risk must be "mitigated": accepting it is not enough. A high risk must not
    be "open". Every risk that is "accepted" needs an owner.
    """
    raise NotImplementedError


def check_rollback(release):
    """Return the reasons to block release that come from the rollback plan.

    It needs a target, an owner, and tested must be True. Name each one that is missing.
    """
    raise NotImplementedError


def decide(release):
    """Return {"decision": "go" or "no-go", "reasons": [...], "warnings": [...]}.

    reasons combines the three checks. warnings has the ID of every risk that is accepted,
    so that the decision shows what is still open to attack.
    """
    raise NotImplementedError


def render(release, outcome):
    """Return the decision as a Markdown text.

    It shows the decision in upper case, every version, every reason and every warning.
    """
    raise NotImplementedError
