# Day 31 — API Filtering and Search

## 1. Objective

The objective of Day 31 was to make our API more flexible by implementing filtering and searching functionality.

Previously, GET `/incidents` returned all incidents.

We enhanced it to retrieve incidents based on:
- Severity
- Status
- Assigned person
- Multiple conditions simultaneously
- A specific incident ID

## 2. Understanding Query Parameters

Query parameters allow clients to filter or customise the information returned by an API.

Example:

`/incidents?severity=CRITICAL`

Here:
- `?` indicates the beginning of query parameters.
- `severity` is the parameter name.
- `CRITICAL` is its value.

Multiple query parameters can be combined using `&`.

Example:

`/incidents?severity=HIGH&status=OPEN`

This requests incidents whose severity is HIGH and whose status is OPEN.

## 3. Path Parameters vs Query Parameters

| Path Parameter | Query Parameter |
|---|---|
| Identifies a particular resource | Filters a collection of resources |
| `/incidents/INC-005` | `/incidents?severity=HIGH` |
| Used to identify a specific incident | Used to retrieve matching incidents |

## 4. Optional Query Parameters

We used:

```python
severity: str | None = None
```

Meaning:
- `str`: The value should be a string.
- `None`: The value can be absent.
- `= None`: The parameter is optional.

Both requests are valid:

`/incidents`

`/incidents?severity=HIGH`

## 5. Filtering by Severity

We implemented severity filtering using:

```python
if severity:
    incidents = [
        incident
        for incident in incidents
        if incident.get("severity", "").upper() == severity.upper()
    ]
```

This returns incidents matching the requested severity.

The `.upper()` method makes comparisons case-insensitive.

Therefore, `critical`, `Critical` and `CRITICAL` are treated equally.

## 6. Filtering by Status

We extended the same endpoint to filter incidents by status.

Example:

`/incidents?status=OPEN`

The API returns only incidents whose status is OPEN.

## 7. Combined Filtering

We implemented multiple filters in one endpoint.

Example:

`/incidents?severity=CRITICAL&status=OPEN`

The API first filters by severity and then filters the resulting list by status.

Both conditions must be satisfied.

This is called AND filtering.

## 8. Filtering by Assigned Person

We added an `assigned_to` query parameter.

Example:

`/incidents?assigned_to=Rahul`

Important expression:

```python
(incident.get("assigned_to") or "").lower()
```

This safely handles incidents that have not been assigned.

If `assigned_to` is `None`, the expression returns an empty string instead.

This prevents errors when calling `.lower()`.

## 9. Searching by Incident ID

We created:

`GET /incidents/{incident_id}`

This endpoint retrieves one specific incident.

Its logic:
1. Load all incidents.
2. Iterate through the list.
3. Compare each incident ID with the requested ID.
4. Return the matching incident.
5. If no match exists, raise HTTP 404.

## 10. Understanding HTTP 404 vs Empty Lists

Filtering request:

`/incidents?severity=BANANA`

If no incidents match, the API returns:

```json
[]
```

Searching request:

`/incidents/INC-999`

If the incident does not exist, the API returns:

```json
{
    "detail": "Incident not found"
}
```

The difference is that an empty filtered collection is valid, whereas a requested individual resource may not exist.

## 11. API Endpoints After Day 31

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/incidents` | Retrieve all incidents |
| GET | `/incidents?severity=HIGH` | Filter by severity |
| GET | `/incidents?status=OPEN` | Filter by status |
| GET | `/incidents?assigned_to=Rahul` | Filter by assignee |
| GET | `/incidents/{incident_id}` | Retrieve a specific incident |
| POST | `/incidents` | Create an incident |
| PUT | `/incidents/{incident_id}/status` | Update status |
| PUT | `/incidents/{incident_id}/assign` | Assign an incident |
| DELETE | `/incidents/{incident_id}` | Delete an incident |

## 12. Testing

We tested the endpoints using FastAPI Swagger UI:

`http://127.0.0.1:8000/docs`

Tests included:
- Filtering by severity.
- Filtering by status.
- Filtering by assigned person.
- Combining multiple filters.
- Searching by incident ID.
- Testing an ID that does not exist.
- Testing filters with no matching incidents.

## 13. Commands

Start the server:

```bash
cd ~/projects/log-monitoring-system
source venv/bin/activate
PYTHONPATH=src uvicorn main:app --reload
```

Inspect incident data:

```bash
cat data/incidents.json
```

**Day 31 Status: COMPLETE**