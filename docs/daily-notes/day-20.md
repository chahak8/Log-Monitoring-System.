# Day 20 — Incident Grouping and Duplicate Detection

## 1. Objective

The objective of Day 20 was to group related incidents together instead of displaying every detected event separately.

For example, if a database failure occurs five times, our system should identify that all five events belong to the same detection rule.

We implemented:
- Incident grouping.
- Duplicate event counting.
- Nested dictionaries.
- Storing original events inside groups.
- Grouping reports.

## 2. Incident Grouping

Incident grouping means organizing related incidents under a common category.

Example:

Instead of displaying:

- Database failure
- Database failure
- Database failure
- Memory usage warning

We group them into:

- Database Failure Detection — 3 occurrences.
- Memory Usage Detection — 1 occurrence.

## 3. group_incidents()

```python
def group_incidents(prioritized_events):

    grouped_incidents = {}

    for event in prioritized_events:

        rule_name = event["rule_name"]

        if rule_name not in grouped_incidents:

            grouped_incidents[rule_name] = {

                "rule_name": rule_name,
                "severity": event["severity"],
                "count": 0,
                "events": []

            }

        grouped_incidents[rule_name]["count"] += 1

        grouped_incidents[rule_name]["events"].append(event)

    return list(grouped_incidents.values())
```

### Explanation

**Empty dictionary**

```python
grouped_incidents = {}
```

Stores all incident groups.

**Looping through incidents**

```python
for event in prioritized_events:
```

Processes each incident individually.

**Extracting the rule name**

```python
rule_name = event["rule_name"]
```

Gets the detection rule responsible for the incident.

**Checking whether a group exists**

```python
if rule_name not in grouped_incidents:
```

If the group doesn't exist, Python creates a new one.

**Creating a group**

Each group contains:

| Key | Purpose |
|---|---|
| rule_name | Detection rule name |
| severity | Incident severity |
| count | Number of occurrences |
| events | Original events belonging to the group |

**Increasing the counter**

```python
grouped_incidents[rule_name]["count"] += 1
```

Increases the occurrence count every time another matching event appears.

**Storing original events**

```python
grouped_incidents[rule_name]["events"].append(event)
```

Preserves the original incident details.

**Returning groups**

```python
return list(grouped_incidents.values())
```

Extracts the dictionary values and converts them into a list.

## 4. generate_grouping_report()

```python
def generate_grouping_report(grouped_incidents):

    print("\n===== INCIDENT GROUPING REPORT =====")

    if not grouped_incidents:

        print("No incidents available for grouping.")
        return

    for group in grouped_incidents:

        print("\nRule:", group["rule_name"])

        print("Severity:", group["severity"])

        print("Occurrences:", group["count"])

        print("-----------------------------")
```

This function generates a readable report containing:
- Detection rule.
- Severity.
- Number of occurrences.

## 5. Main Program Integration

```python
grouped_incidents = group_incidents(prioritized_events)

generate_grouping_report(grouped_incidents)
```

The program first groups the prioritized incidents and then generates the grouping report.

## 6. Concepts Learned

| Concept | Explanation |
|---|---|
| Dictionary grouping | Organizing related items using a common key |
| Nested dictionaries | Dictionaries stored inside another dictionary |
| `if key not in dictionary` | Checks whether a group exists |
| `append()` | Adds an item to a list |
| `+= 1` | Increases a counter |
| `.values()` | Retrieves dictionary values |
| `list()` | Converts an iterable into a list |

## 7. Day 20 Project Progress

Our system can now:

1. Detect incidents using multiple patterns.
2. Assign severity levels.
3. Count incidents by severity.
4. Prioritize incidents.
5. Group related incidents.
6. Count repeated occurrences.
7. Preserve original incident details.

**Status: COMPLETED.**