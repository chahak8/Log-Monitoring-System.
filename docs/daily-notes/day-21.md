# Day 21 — Incident Frequency Analysis

## 1. Objective

The objective of Day 21 was to analyze how frequently incidents occur and classify them according to their occurrence count.

We implemented:
- Incident frequency analysis.
- Frequency classification.
- Frequency reporting.
- Separate testing for frequency analysis.

## 2. Frequency Categories

We used the following project-defined thresholds:

| Occurrences | Frequency Status |
|---|---|
| 1 | NORMAL |
| 2–3 | REPEATED |
| 4 or more | FREQUENT |

These thresholds are configurable and are not universal industry standards.

## 3. analyze_incident_frequency()

```python
def analyze_incident_frequency(grouped_incidents):

    for group in grouped_incidents:

        count = group["count"]

        if count >= 4:

            group["frequency_status"] = "FREQUENT"

        elif count >= 2:

            group["frequency_status"] = "REPEATED"

        else:

            group["frequency_status"] = "NORMAL"

    return grouped_incidents
```

### Explanation

- `for group in grouped_incidents`: Iterates through every incident group.
- `count = group["count"]`: Extracts the occurrence count.
- `if count >= 4`: Classifies incidents with four or more occurrences as FREQUENT.
- `elif count >= 2`: Classifies incidents with two or three occurrences as REPEATED.
- `else`: Classifies incidents with one occurrence as NORMAL.
- `return grouped_incidents`: Returns the updated incident groups.

The function adds a new key called `frequency_status` to every group.

## 4. generate_frequency_report()

```python
def generate_frequency_report(grouped_incidents):

    print("\n===== INCIDENT FREQUENCY REPORT =====")

    if not grouped_incidents:

        print("No incidents available for frequency analysis.")
        return

    for group in grouped_incidents:

        print("\nRule:", group["rule_name"])

        print("Severity:", group["severity"])

        print("Occurrences:", group["count"])

        print("Frequency:", group["frequency_status"])

        print("-----------------------------")
```

This function displays:
- Detection rule.
- Severity.
- Occurrence count.
- Frequency status.

## 5. Main Program Integration

```python
grouped_incidents = analyze_incident_frequency(grouped_incidents)

generate_frequency_report(grouped_incidents)
```

The program analyzes the occurrence count of each group and generates a frequency report.

## 6. Separate Testing

Created:

`tests/test_frequency.py`

The test checked three cases:

| Rule | Count | Expected Status |
|---|---:|---|
| Database Failure | 1 | NORMAL |
| Unauthorized Access | 2 | REPEATED |
| Memory Usage | 5 | FREQUENT |

Command:

```bash
python3 tests/test_frequency.py
```

## 7. Important Concepts Learned

| Concept | Explanation |
|---|---|
| Frequency analysis | Measuring how often an incident occurs |
| `if`, `elif`, `else` | Conditional decision-making |
| Mutable objects | Objects that can be modified after creation |
| Dictionary updates | Adding new keys and values |
| Separate test files | Testing individual functions independently |

## 8. Severity vs Frequency

These are two different measurements.

- Severity tells us how serious an incident is.
- Frequency tells us how often it occurs.

For example, a WARNING incident can occur frequently without becoming CRITICAL automatically.

Both measurements are useful when deciding whether an incident needs escalation.

## 9. Day 21 Status

**COMPLETED.**

Our monitoring system can now group related incidents, count their occurrences, and classify their frequency.