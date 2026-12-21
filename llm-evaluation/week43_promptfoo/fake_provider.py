"""An offline provider for Promptfoo. It answers with the context it was given.

Promptfoo calls call_api for every test.
"""


def call_api(prompt, options, context):
    values = context.get("vars", {})
    evidence = str(values.get("context", "")).strip()
    return {"output": evidence or "I do not know."}
