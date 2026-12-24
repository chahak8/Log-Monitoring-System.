# Day 25 — Incident Assignment and Ownership

## 1. Objective

On Day 23, we created incident records.

On Day 24, we implemented incident status updates.

However, our system still didn't know who was responsible for handling each incident.

Today, we implemented incident assignment and ownership.

## 2. New Incident Fields

We added two fields to our incident dictionary:

```python
"assigned_to": None,
"assigned_at": None
```

### assigned_to

Stores the name of the person responsible for investigating the incident.

Initially, its value is `None` because nobody has been assigned.

Example:

```python
"assigned_to": "Rahul"
```

### assigned_at

Stores the date and time when the incident was assigned.

We use:

```python
datetime.now().strftime("%Y-%m-%d %H:%M:%S")
```

## 3. Creating the assign_incident() Function

```python
def assign_incident(incidents, incident_id, assigned_to):

    for incident in incidents:

        if incident["incident_id"] == incident_id:

            incident["assigned_to"] = assigned_to

            incident["assigned_at"] = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            print("Incident assigned successfully.")
            print("Assigned to:", assigned_to)
            print("Assigned at:", incident["assigned_at"])

            return True

    print("Incident not found.")
    return False
```

### Explanation

**Function parameters:**

- `incidents`: List containing incident dictionaries.
- `incident_id`: ID of the incident we want to assign.
- `assigned_to`: Name of the person responsible.

**Searching for the incident:**

```python
for incident in incidents:
```

Loops through the incident list.

```python
if incident["incident_id"] == incident_id:
```

Checks whether the current incident matches the requested ID.

**Updating ownership:**

```python
incident["assigned_to"] = assigned_to
```

Stores the assigned person's name.

**Recording assignment time:**

```python
incident["assigned_at"] = datetime.now().strftime(
    "%Y-%m-%d %H:%M:%S"
)
```

Records when the assignment occurred.

**Returning success:**

```python
return True
```

Indicates successful assignment.

If the incident doesn't exist:

```python
print("Incident not found.")
return False
```

The function reports failure.

## 4. Updating the Incident Report

We added:

```python
print("Assigned To:", incident["assigned_to"])
print("Assigned At:", incident["assigned_at"])
```

This displays ownership information in the incident register.

## 5. Testing

Created:

`tests/test_incident_assignment.py`

Executed:

```bash
python3 tests/test_incident_assignment.py
```

Tested:
- Creating incidents.
- Assigning INC-001 to Rahul.
- Assigning INC-002 to Priya.
- Recording assignment timestamps.
- Displaying updated incident records.

## 6. Important Concepts Learned

1. Python dictionaries.
2. `None` values.
3. Updating dictionary fields.
4. Searching using incident IDs.
5. Function parameters.
6. datetime and strftime.
7. Incident ownership.
8. Assignment timestamps.
9. Boolean return values.

## 7. Important Observation

If an incident is reassigned from Rahul to Priya, the current implementation replaces Rahul with Priya.

It only stores the latest assigned person.

It does not preserve previous assignments.

We will address this limitation using incident history.

**Day 25 Status: COMPLETED**