# Day 26 — Incident History and Tracking

## 1. Objective

The objective of Day 26 was to maintain a complete history of an incident throughout its lifecycle.

Previously, our system stored only the current information.

For example:
- Current status.
- Currently assigned person.
- Current escalation level.

However, it did not preserve previous changes.

We implemented incident history to solve this problem.

## 2. Current State vs Historical Records

Current state represents the latest information about an incident.

Historical records preserve all important events that happened to it.

Example:

Current assignment:
```python
"assigned_to": "Priya"
```

Assignment history:
- Rahul was assigned.
- Priya was assigned later.

The current field stores only the latest assignment, whereas history preserves both events.

## 3. Adding the History Field

Inside the incident dictionary:

```python
"history": []
```

We use a list because one incident can have multiple historical events.

Initially, the list is empty.

## 4. Creating add_incident_history()

```python
def add_incident_history(incident, action, details=None):

    history_entry = {
        "action": action,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "details": details
    }

    incident["history"].append(history_entry)
```

### Parameters

- `incident`: Incident dictionary being updated.
- `action`: Event that occurred.
- `details`: Additional information about the event.

`details=None` means that additional information is optional.

### Creating a history entry

Each history entry is a dictionary containing:
- Action.
- Timestamp.
- Details.

### append()

```python
incident["history"].append(history_entry)
```

Adds the new entry to the existing history list.

It does not replace previous entries.

## 5. Recording Incident Creation

Inside `create_incidents()`, we added:

```python
add_incident_history(
    incident,
    "CREATED",
    {"status": "OPEN"}
)
```

This records the creation of the incident as its first historical event.

## 6. Recording Status Updates

Inside `update_incident_status()`, we added:

```python
add_incident_history(
    incident,
    "STATUS_UPDATED",
    {
        "old_status": old_status,
        "new_status": new_status
    }
)
```

This records both the previous and updated status.

Example:

OPEN → IN_PROGRESS

This allows us to understand how the incident progressed.

## 7. Recording Assignments

Inside `assign_incident()`, we added:

```python
add_incident_history(
    incident,
    "ASSIGNED",
    {"assigned_to": assigned_to}
)
```

Whenever an incident is assigned, the assignment is recorded.

Even if the incident is reassigned, previous assignments remain in history.

## 8. Generating the History Report

```python
def generate_incident_history_report(incidents, incident_id):

    for incident in incidents:

        if incident["incident_id"] == incident_id:

            print("\n===== INCIDENT HISTORY =====")
            print("Incident ID:", incident_id)

            for entry in incident["history"]:

                print("\nAction:", entry["action"])
                print("Timestamp:", entry["timestamp"])
                print("Details:", entry["details"])

            return

    print("Incident not found.")
```

### Important concepts

**First loop:** Finds the requested incident.

**Second loop:** Displays every historical entry belonging to that incident.

This is an example of nested loops.

## 9. Testing

Created:

`tests/test_incident_history.py`

The test performed these operations:

1. Created an incident.
2. Assigned it to Rahul.
3. Updated its status to IN_PROGRESS.
4. Reassigned it to Priya.
5. Updated its status to RESOLVED.
6. Generated its history report.

Expected history:

| No. | Action | Details |
|---|---|---|
| 1 | CREATED | OPEN |
| 2 | ASSIGNED | Rahul |
| 3 | STATUS_UPDATED | OPEN → IN_PROGRESS |
| 4 | ASSIGNED | Priya |
| 5 | STATUS_UPDATED | IN_PROGRESS → RESOLVED |

## 10. Concepts Learned

1. Current state vs historical records.
2. Nested dictionaries.
3. Lists containing dictionaries.
4. Optional function parameters.
5. Default values.
6. `.append()`.
7. Nested loops.
8. Event tracking.
9. Incident lifecycle tracking.
10. Timestamp recording.

## 11. Project Progress

Our system can now maintain a record of important changes throughout an incident's lifecycle.

However, our records still exist only in Python memory while the program is running.

The next objective is persistent storage.

**Day 26 Status: LESSON COMPLETED — practical verification pending.**