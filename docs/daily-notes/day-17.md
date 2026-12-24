# Day 17 — Multiple Pattern Matching

## 1. Objective

The objective was to improve our rule-based detection engine so that it could recognize different phrases describing the same type of incident.

Previously, each detection rule supported only one pattern. We upgraded it to support multiple alternative patterns.

## 2. File Modified

`src/rule_engine.py`

## 3. Concepts Learned

### A. Multiple Patterns

Earlier:

```python
"pattern": "database connection failed"
```

Now:

```python
"patterns": [
    "database connection failed",
    "unable to connect to database",
    "database server connection lost"
]
```

A single rule can now recognize multiple descriptions of the same problem.

### B. any()

The `any()` function returns True if at least one condition in an iterable is True.

Example:

```python
numbers = [2, 4, 7, 8]

result = any(number % 2 != 0 for number in numbers)
```

Output:

```text
True
```

At least one number is odd.

### C. Difference Between any() and all()

- `any()` returns True if at least one condition is True.
- `all()` returns True only if every condition is True.

### D. Pattern Matching

```python
pattern in message
```

Checks whether a particular pattern exists inside a message.

### E. Generator Expression

```python
pattern in message
for pattern in rule["patterns"]
```

Checks each pattern one by one.

We use it inside `any()` to determine whether any alternative pattern matches.

### F. Case Normalization

```python
message = log["message"].lower()
```

Converts the message into lowercase so that matching does not fail because of capitalization differences.

## 4. Updated Detection Logic

```python
matched = any(
    pattern in message
    for pattern in rule["patterns"]
)
```

If `matched` is True, the event is added to `detected_events`.

## 5. Testing

We tested:

- Database connection problems.
- Memory usage problems.
- Unauthorized login attempts.
- Normal application startup.
- Disk space problems.

Expected result: Four events detected, with normal application startup excluded.

Command:

```bash
python3 src/rule_engine.py
```

## 6. Important Limitation

Our system currently uses phrase matching.

It can produce false positives when a matching phrase appears in a message that describes the event as not having occurred.

For example:

`No unauthorized access detected`

The phrase still matches, even though the message describes the absence of unauthorized access.

## 7. Day 17 Outcome

Improved the detection engine to support multiple alternative patterns for each detection rule using `any()`.

**Status: Complete.**