# Day 24 — Incident Status Updates

## 1. Objective

On Day 23, we created structured incident records.

However, every incident was initially assigned the status OPEN.

Today, we implemented a function to update an incident's status as it progresses through its lifecycle.

## 2. Incident Lifecycle

Our system currently recognizes four statuses:

| Status | Meaning |
|---|---|
| OPEN | Incident detected but not yet investigated. |
| IN_PROGRESS | Incident is currently being investigated. |
| RESOLVED | The underlying problem has been fixed. |
| CLOSED | Investigation and resolution are complete. |

Typical lifecycle:

OPEN → IN_PROGRESS → RESOLVED → CLOSED

## 3. Defining Valid Statuses

```python
VALID_STATUSES = {
    "OPEN",
    "IN_PROGRESS",
    "RESOLVED",
    "CLOSED"
}
```

We use a Python set to store the statuses accepted by our system.

This prevents invalid or inconsistent status values.

## 4. update_incident_status()

```python
def update_incident_status(incidents, incident_id, new_status):
```

Parameters:
- `incidents`: List containing incident dictionaries.
- `incident_id`: ID of the incident we want to update.
- `new_status`: New status we want to assign.

### A. Convert to uppercase

```python
new_status = new_status.upper()
```

Converts lowercase input into uppercase.

Example: `open` becomes `OPEN`.

This prevents mismatches during validation.

### B. Validate the status

```python
if new_status not in VALID_STATUSES:
    print("Invalid incident status.")
    return False
```

Checks whether the requested status belongs to our approved set.

If it doesn't, the update is rejected.

### C. Search for the incident

```python
for incident in incidents:
```

Loops through all incident dictionaries.

We use a loop because we need to find the incident with the requested ID.

### D. Match the incident ID

```python
if incident["incident_id"] == incident_id:
```

Compares the ID stored in the current incident with the ID provided by the user.

### E. Save the previous status

```python
old_status = incident["status"]
```

Stores the existing status before changing it.

### F. Update the status

```python
incident["status"] = new_status
```

Modifies the existing incident dictionary.

It does not create a new incident.

### G. Return success

```python
return True
```

Indicates that the incident was successfully updated.

### H. Handle missing incidents

```python
print("Incident not found.")
return False
```

These statements are outside the for loop.

They execute only after the entire list has been searched without finding a matching ID.

`return False` indicates that the update failed.

## 5. Boolean Return Values

| Statement | Returned value |
|---|---|
| `return True` | True |
| `return False` | False |
| `return` | None |
| No return statement | None |

These values allow other parts of the program to understand whether an operation succeeded.

## 6. Testing

Created:

`tests/test_incident_status.py`

Executed:

```bash
python3 tests/test_incident_status.py
```

The test:
1. Creates two incidents.
2. Updates INC-001 to IN_PROGRESS.
3. Updates INC-002 to RESOLVED.
4. Displays the updated incident register.

## 7. Concepts Learned

1. Python sets.
2. Membership checking using `in` and `not in`.
3. String method `.upper()`.
4. Searching through lists using loops.
5. Updating dictionary values.
6. Boolean return values.
7. Early returns.
8. Input validation.
9. Handling missing records.
10. Incident lifecycle management.

## 8. Project Progress

Our system can now create incidents and update their statuses.

The next step is to assign incidents to people responsible for investigating them.

**Day 24 Status: LESSON COMPLETED — practical verification pending.**