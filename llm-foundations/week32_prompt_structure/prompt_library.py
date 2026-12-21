"""Week 32 assignment: load, check and fill versioned prompts.

Check your work:
    python -m pytest checks/test_week32.py
"""

import json
from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field

PROMPTS = Path(__file__).parent / "prompts"


class Prompt(BaseModel):
    """One prompt version.

    name, objective, expected_behaviour, system and user: text, not empty
    version: a whole number from 1
    Unknown fields are rejected.
    """

    pass


def load_prompts(folder=PROMPTS):
    """Return {(name, version): Prompt} for every JSON file in the folder.

    Each file must be called name_vN.json and match its contents. Otherwise raise
    ValueError with the file name.
    """
    raise NotImplementedError


def get_prompt(prompts, name, version=None):
    """Return the requested version, or the latest if version is None.

    Raise KeyError, naming the prompt, if it does not exist.
    """
    raise NotImplementedError


def changed_fields(old, new):
    """Return the sorted names of the fields that differ between two prompts, except version."""
    raise NotImplementedError
