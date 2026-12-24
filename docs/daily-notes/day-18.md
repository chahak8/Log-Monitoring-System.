# Day 18 — Detection Severity Analysis and Reporting

## 1. Objective

The objective was to analyze detected incidents according to their severity and generate a summary report.

Previously, our detection engine could identify suspicious events. We improved it to count incidents by severity and calculate the total number of incidents.

## 2. File Modified

`src/rule_engine.py`

## 3. Functions Created

### A. analyze_detection_severity()

```python
def analyze_detection_severity(detected_events):

    severity_counts = {}

    for event in detected_events:

        severity = event["severity"]

        severity_counts[severity] = severity_counts.get(severity, 0) + 1

    return severity_counts
```

This function counts the number of incidents belonging to each severity category.

### B. generate_detection_report()

```python
def generate_detection_report(severity_counts):

    print("\n===== DETECTION SEVERITY REPORT =====")

    if not severity_counts:

        print("No incidents detected.")
        return

    for severity, count in severity_counts.items():

        print(severity, ":", count, "incidents")

    total_incidents = sum(severity_counts.values())

    print("-----------------------------")
    print("Total incidents:", total_incidents)
```

This function displays the severity summary and total number of incidents.

## 4. Important Concepts Learned

### A. Dictionary

Stores severity categories as keys and their corresponding counts as values.

Example:

```python
{
    "HIGH": 2,
    "WARNING": 1,
    "CRITICAL": 1
}
```

### B. Dictionary .get()

```python
severity_counts.get(severity, 0)
```

Retrieves the value associated with a key. If the key doesn't exist, it returns 0.

### C. Dictionary .items()

Returns both keys and values.

### D. Dictionary .values()

Returns only dictionary values.

### E. sum()

```python
sum(severity_counts.values())
```

Calculates the total number of incidents.

### F. Empty Dictionary Checking

```python
if not severity_counts:
```

Checks whether the dictionary is empty.

### G. Function Composition

We combined multiple functions to create a complete workflow:

1. Detect suspicious events.
2. Analyze their severity.
3. Generate a summary report.

## 5. Testing

Tested normal detection results and empty input.

Command:

```bash
python3 src/rule_engine.py
```

Expected normal result:

- HIGH: 2 incidents
- WARNING: 1 incident
- CRITICAL: 1 incident
- Total: 4 incidents

Empty input correctly displays:

`No incidents detected.`

## 6. Day 18 Outcome

Our system can now count detected incidents by severity and generate a readable summary report.

**Status: Complete.**