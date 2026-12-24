# Day 16 — Introduction to the Rule-Based Detection Engine

## 1. Objective

The objective was to build the initial version of a rule-based detection engine that identifies suspicious events from structured log entries.

Previously, our project could collect logs, parse them, count errors, and identify error spikes.

Now, we are teaching our system to recognize specific suspicious activities.

## 2. File Created

`src/rule_engine.py`

## 3. What is a Rule-Based Detection Engine?

A rule-based detection engine examines log messages against predefined conditions called detection rules.

Example:

If a log contains:

`Unauthorized access detected`

The system identifies it as an unauthorized access event and assigns it CRITICAL severity.

## 4. Detection Rules

We created a list of dictionaries:

```python
DETECTION_RULES = [
    {
        "pattern": "unauthorized access",
        "rule_name": "Unauthorized Access Detection",
        "severity": "CRITICAL"
    }
]
```

Each dictionary stores:

- Pattern: Text to search for.
- Rule name: Name of the detected event.
- Severity: Importance of the event.

## 5. Main Function

```python
def detect_rule_matches(parsed_logs):

    detected_events = []

    for log in parsed_logs:

        message = log["message"].lower()

        for rule in DETECTION_RULES:

            if rule["pattern"] in message:

                detected_events.append({
                    "date": log["date"],
                    "time": log["time"],
                    "rule_name": rule["rule_name"],
                    "severity": rule["severity"],
                    "message": log["message"]
                })

    return detected_events
```

## 6. Important Concepts Learned

### A. Nested Loops

A loop inside another loop.

In our engine:

- Outer loop iterates through log entries.
- Inner loop iterates through detection rules.

### B. String Matching

We use:

```python
if rule["pattern"] in message:
```

The `in` operator checks whether a particular string exists inside another string.

### C. Case Normalization

```python
message = log["message"].lower()
```

Converts the message into lowercase to make matching case-insensitive.

### D. append()

```python
detected_events.append(...)
```

Adds a detected event to the result list.

### E. return

Returns the complete list of detected events to the calling function.

### F. Main Guard

```python
if __name__ == "__main__":
```

Ensures that the testing code runs only when the file is executed directly, not when imported.

## 7. Testing

We created sample parsed logs containing:

1. Database connection failure.
2. High memory usage.
3. Unauthorized access.
4. Normal application startup.

The first three should match our detection rules. The normal application startup should not.


## 8. Current Limitation

Our detection engine currently searches for predefined phrases.

For example, a rule for `database connection failed` may not recognize a differently worded message describing the same issue.

We will improve this in the next stage by supporting multiple patterns per rule.

## 9. Day 16 Outcome

Created the first version of a rule-based detection engine that identifies specific suspicious events and assigns severity levels.

**Status: Complete.**