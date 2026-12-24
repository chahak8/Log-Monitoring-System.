# Day 22 — Incident Escalation and Decision Engine

## 1. Objective

The objective of Day 22 was to combine incident severity and frequency to determine whether an incident requires escalation.

We implemented:
- Incident escalation logic.
- Multiple-condition checking.
- A rule-based decision engine.
- Escalation reporting.
- Separate tests for escalation scenarios.

## 2. Escalation Rules

We created the following project-defined rules:

| Severity | Frequency | Escalation |
|---|---|---|
| CRITICAL | Any | IMMEDIATE |
| HIGH | FREQUENT | ESCALATE |
| HIGH | REPEATED | REVIEW |
| HIGH | NORMAL | NORMAL |
| WARNING | FREQUENT | REVIEW |
| WARNING | REPEATED | NORMAL |
| WARNING | NORMAL | NORMAL |
| INFO | Any | NORMAL |

## 3. determine_escalation()

```python
def determine_escalation(grouped_incidents):

    for group in grouped_incidents:

        severity = group["severity"]

        frequency = group["frequency_status"]

        if severity == "CRITICAL":

            group["escalation_status"] = "IMMEDIATE"

        elif severity == "HIGH" and frequency == "FREQUENT":

            group["escalation_status"] = "ESCALATE"

        elif severity == "HIGH" and frequency == "REPEATED":

            group["escalation_status"] = "REVIEW"

        elif severity == "WARNING" and frequency == "FREQUENT":

            group["escalation_status"] = "REVIEW"

        else:

            group["escalation_status"] = "NORMAL"

    return grouped_incidents
```

### Explanation

- `severity = group["severity"]`: Retrieves incident severity.
- `frequency = group["frequency_status"]`: Retrieves frequency classification.
- `if severity == "CRITICAL"`: Assigns immediate attention.
- `elif`: Checks additional conditions if previous conditions are false.
- `and`: Requires both conditions to be True.
- `else`: Handles all remaining combinations.
- `return grouped_incidents`: Returns the updated groups.

## 4. generate_escalation_report()

```python
def generate_escalation_report(grouped_incidents):

    print("\n===== INCIDENT ESCALATION REPORT =====")

    if not grouped_incidents:

        print("No incidents available for escalation.")
        return

    for group in grouped_incidents:

        print("\nRule:", group["rule_name"])

        print("Severity:", group["severity"])

        print("Frequency:", group["frequency_status"])

        print("Escalation:", group["escalation_status"])

        print("-----------------------------")
```

This function displays the incident rule, severity, frequency, and escalation decision.

## 5. Main Program Integration

```python
grouped_incidents = determine_escalation(grouped_incidents)

generate_escalation_report(grouped_incidents)
```

The program uses the existing grouped incidents to determine escalation status and generate a report.

## 6. Testing

Created:

`tests/test_escalation.py`

Tested five combinations:

| Severity | Frequency | Expected Escalation |
|---|---|---|
| CRITICAL | NORMAL | IMMEDIATE |
| HIGH | FREQUENT | ESCALATE |
| HIGH | REPEATED | REVIEW |
| WARNING | FREQUENT | REVIEW |
| WARNING | NORMAL | NORMAL |

Command:

```bash
python3 tests/test_escalation.py
```

## 7. Important Concepts Learned

| Concept | Explanation |
|---|---|
| Incident escalation | Increasing attention given to an incident |
| `and` operator | Both conditions must be True |
| `if`, `elif`, `else` | Conditional decision-making |
| Rule-based decision engine | Making decisions using predefined conditions |
| Dictionary updates | Adding new information to existing dictionaries |

## 8. Day 22 Project Progress

Our system can now:
1. Detect incidents.
2. Assign severity.
3. Prioritize incidents.
4. Group related incidents.
5. Analyze frequency.
6. Determine escalation status.
7. Generate escalation reports.

**Status: COMPLETED.**