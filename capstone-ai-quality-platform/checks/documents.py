"""Finds the unfinished parts of a Markdown document. Used by the checks: do not edit."""

import re


def find_gaps(path):
    """Return a list of problems: TODO markers, empty table cells and empty sections."""
    gaps, lines = [], path.read_text(encoding="utf-8").splitlines()
    heading, has_content, in_code, after_rule = None, True, False, False
    for number, line in enumerate(lines, 1):
        text = line.strip()
        if "TODO" in text:
            gaps.append(f"line {number}: TODO")
        if text.startswith("```"):
            in_code = not in_code
            has_content = True
            continue
        found = None if in_code else re.match(r"(#+) (.+)", text)
        if found:
            if heading and not has_content and len(found[1]) <= heading[0]:
                gaps.append(f"empty section: {heading[1]}")
            heading, has_content, after_rule = (len(found[1]), found[2]), False, False
            continue
        if text.startswith("|") and not in_code:
            if re.fullmatch(r"[|\s:-]+", text) and "-" in text:
                after_rule = True
            elif after_rule and any(not cell.strip() for cell in text.strip("|").split("|")):
                gaps.append(f"line {number}: empty table cell")
        elif not text:
            after_rule = False
        has_content = has_content or bool(text)
    if heading and not has_content:
        gaps.append(f"empty section: {heading[1]}")
    return gaps
