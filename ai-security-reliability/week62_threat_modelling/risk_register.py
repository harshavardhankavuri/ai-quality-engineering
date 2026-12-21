"""Week 62 assignment: validate the risk register.

Run it from the ai-security-reliability folder:
    python week62_threat_modelling/risk_register.py

Check your work:
    python -m pytest checks/test_week62.py
"""

import json
import sys
from pathlib import Path

try:
    from week62_threat_modelling.exercises import rank_risks, risk_level
except ModuleNotFoundError:  # when this file is run directly
    from exercises import rank_risks, risk_level

REGISTER = Path(__file__).parent / "risk_register.json"
TEXT_FIELDS = ("id", "component", "risk", "mitigation", "owner")
TREATMENTS = ("mitigate", "accept", "transfer", "avoid")


def check_register(risks):
    """Return a list of problems as text, each naming the risk's ID (or "row N", counting
    from 1, if it has none).

    - each of TEXT_FIELDS must be text that is not blank
    - likelihood and impact must be whole numbers from 1 to 5
    - treatment must be one of TREATMENTS
    - IDs must be unique
    - a critical or high risk must have evidence (the name of a test)
    - a critical risk must not be accepted
    Report every problem. Skip the last two rules if likelihood or impact is invalid.
    """
    raise NotImplementedError


def main():
    risks = json.loads(REGISTER.read_text(encoding="utf-8"))
    problems = check_register(risks)
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    for risk in rank_risks(risks):
        print(f"{risk_level(risk['likelihood'], risk['impact']):8} {risk['id']} {risk['risk']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
