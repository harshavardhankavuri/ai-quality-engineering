# Week 04: Conditions and branching

Conditions let a program choose what to do based on data. You’ve already used values and operators; now you’ll use comparisons and Boolean logic to make decisions.

## 1. `if`, `elif`, and `else`

An `if` statement runs its indented body when its condition is `True`:

```python
pass_rate = 96

if pass_rate >= 90:
    print("Meets the minimum")
```

Python evaluates `pass_rate >= 90`, gets `True`, and runs the `print`.

Add `else` for the other outcome:

```python
if pass_rate >= 90:
    print("Meets the minimum")
else:
    print("Below the minimum")
```

Use `elif` (“else if”) to check another condition when earlier ones were false:

```python
if pass_rate >= 98:
    print("GO")
elif pass_rate >= 90:
    print("REVIEW")
else:
    print("NO-GO")
```

Only the first matching branch runs. The order matters: check the highest threshold first.

```python
pass_rate = 99

if pass_rate >= 90:
    print("REVIEW")
elif pass_rate >= 98:
    print("GO")
```

This prints `"REVIEW"` because the first condition already matched. Put the `>= 98` check first to get `"GO"`.

## 2. Comparison operators

Comparisons produce `True` or `False`.

| Operator | Meaning | Example |
|---|---|---|
| `==` | equal to | `status == 200` |
| `!=` | not equal to | `status != 200` |
| `>` | greater than | `rate > 90` |
| `<` | less than | `latency < 500` |
| `>=` | greater than or equal to | `rate >= 90` |
| `<=` | less than or equal to | `retries <= 3` |

A common beginner mistake is using `=` instead of `==`:

```python
status = 200       # assign the value 200
status == 200      # ask whether status equals 200
```

## 3. Conditions with Boolean logic

Combine conditions with `and`, `or`, and `not`.

### `and`: every part must be true

```python
status_code = 200
response_ms = 120

if status_code == 200 and response_ms < 500:
    print("Healthy response")
```

### `or`: at least one part must be true

```python
status_code = 503

if status_code >= 500 or response_ms > 1000:
    print("Investigate")
```

### `not`: reverse a Boolean value

```python
locked = False

if not locked:
    print("Account can be used")
```

Use parentheses when a condition has a mix of `and` and `or`, so the intended grouping is clear:

```python
if (status_code == 200 and response_ms < 500) or test_is_exempt:
    print("Acceptable")
```

## 4. Chained comparisons

Python supports readable range checks:

```python
if 200 <= status_code < 300:
    print("Success")
```

That means `status_code` is at least `200` and less than `300`.

It’s equivalent to:

```python
if status_code >= 200 and status_code < 300:
    print("Success")
```

## 5. Separate `if` statements versus `if`/`elif`

Separate `if` statements are each checked independently. More than one body can run:

```python
score = 95

if score >= 50:
    print("Passed")

if score >= 90:
    print("High score")
```

This prints both messages.

With `elif`, Python stops after the first matching branch:

```python
if score >= 90:
    print("High score")
elif score >= 50:
    print("Passed")
```

This prints only `"High score"`. Use `if`/`elif` when outcomes exclude each other, like choosing one classification. Use separate `if` statements when multiple rules can apply.

## 6. Truthiness: values used as conditions

An `if` condition does not have to be written as a comparison. Python treats some values as false:

- `False`
- `None`
- `0`
- `""` (empty string)
- `[]`, `{}`, and `set()` (empty collections)

Most other values are true, including non-empty strings and collections.

```python
results = []

if results:
    print("There are results")
else:
    print("No results")
```

An empty list is falsy, so this prints `"No results"`.

For optional text, check whether it has non-space characters:

```python
name = "   "

if name and name.strip():
    print(name.strip())
else:
    print("unnamed test")
```

## 7. A subtle trap with `or`

The expression `value or fallback` returns the fallback whenever `value` is falsy:

```python
retries = 0
print(retries or 3)  # 3
```

That may be wrong if zero is a valid value. Check specifically for `None` instead:

```python
if retries is None:
    retries = 3
```

`is None` is the standard way to check whether a value is `None`.

## 8. Turn rules into a decision table

Before writing branches, list the cases and expected outcomes. For the course’s release classifier, the rules are:

| Critical failures? | Pass rate | Outcome |
|---|---:|---|
| Yes | Any | NO-GO |
| No | Below 90 | NO-GO |
| No | 90 to below 98 | REVIEW |
| No | 98 or higher | GO |

Then translate those rules directly into code:

```python
def release_decision(critical_failures, pass_rate):
    if critical_failures or pass_rate < 90:
        return "NO-GO"
    elif pass_rate >= 98:
        return "GO"
    else:
        return "REVIEW"
```

Notice the order: the “NO-GO” rules are checked first. If none match, the remaining cases are either “GO” or “REVIEW”.

## 9. Week 04 exercises

Implement the functions in [exercises.py](exercises.py):

1. `status_family(status_code)`: classify HTTP status codes into success, redirect, client error, server error, or unknown.
2. `display_name(name)`: return trimmed text, or `"unnamed test"` when missing.
3. `release_decision(critical_failures, pass_rate)`: implement the decision table above.
4. `login_outcome(user_exists, password_correct, locked)`: apply the login rules in the docstring.

A good routine is: **write a few table rows, turn each row into a test case, then write the branches.** Include boundary values such as `199`, `200`, `299`, and `300` for the status family; `89`, `90`, `97.9`, and `98` for release decisions.

Start by answering these predictions:

```python
rate = 95
if rate > 50:
    print("ok")
elif rate > 90:
    print("great")
```

```python
retries = 0
print(retries or 3)
```

For each, identify the output and explain which condition or truthiness rule determines it.
