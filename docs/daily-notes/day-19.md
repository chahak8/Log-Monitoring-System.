# Day 19 — Incident Prioritization and Sorting

## 1. Objective

The objective of Day 19 was to prioritize detected incidents according to their severity.

In a real monitoring system, incidents do not all have equal importance. A critical security incident should be handled before a warning about memory usage.

We implemented:
- Severity priority mapping.
- Incident sorting.
- Lambda functions.
- Numbered incident reports.

## 2. Severity Priority Dictionary

```python
SEVERITY_PRIORITY = {
    "CRITICAL": 1,
    "HIGH": 2,
    "WARNING": 3,
    "INFO": 4
}
```

This dictionary assigns a numerical priority to each severity.

| Severity | Priority |
|---|---:|
| CRITICAL | 1 |
| HIGH | 2 |
| WARNING | 3 |
| INFO | 4 |

**Important:** A smaller number represents a higher priority.

## 3. prioritize_incidents()

```python
def prioritize_incidents(detected_events):

    prioritized_events = sorted(

        detected_events,

        key=lambda event: SEVERITY_PRIORITY.get(
            event["severity"], 99
        )

    )

    return prioritized_events
```

### Concepts learned

**sorted()**

- Sorts the elements of a list.
- Returns a new sorted list.
- Does not modify the original list.

**key=**

Tells Python which value should be used to sort the elements.

**lambda**

A lambda is a small anonymous function.

Example:

```python
square = lambda number: number * number
```

Equivalent to:

```python
def square(number):
    return number * number
```

In our project:

```python
lambda event: SEVERITY_PRIORITY.get(event["severity"], 99)
```

This extracts the severity from an incident and converts it into its numerical priority.

**.get()**

```python
SEVERITY_PRIORITY.get("UNKNOWN", 99)
```

Returns 99 if the severity does not exist in the dictionary.

This ensures unknown severities are placed after recognized severities.

## 4. generate_priority_report()

```python
def generate_priority_report(prioritized_events):

    print("\n===== PRIORITIZED INCIDENT REPORT =====")

    if not prioritized_events:

        print("No incidents to prioritize.")
        return

    for index, event in enumerate(prioritized_events, start=1):

        print(
            index,
            "|",
            event["severity"],
            "|",
            event["rule_name"],
            "|",
            event["message"]
        )
```

### Concepts learned

**enumerate()**

Allows us to access both the index and the element while looping