# Day 30 — Integrating FastAPI with the Incident Management System

## 1. Objective

The objective was to integrate our existing incident management functionality with FastAPI.

Instead of writing all business logic inside `main.py`, we connected our API endpoints to reusable functions in `incident_manager.py`.

## 2. Understanding Separation of Concerns

Separation of concerns means dividing a program into different modules, where each module has a specific responsibility.

Our architecture:

- `main.py`: Handles HTTP requests, validation and responses.
- `incident_manager.py`: Handles incident management and business logic.
- `incidents.json`: Stores incident information.

This makes our application easier to maintain, test and expand.

## 3. Creating a Reusable Incident Creation Function

We created:

`create_single_incident()`

This function:
1. Accepts the existing incident list and new incident details.
2. Finds the highest existing incident ID.
3. Generates the next unique ID.
4. Creates the incident dictionary.
5. Records the CREATED event in history.
6. Appends the incident to the existing list.
7. Returns the newly created incident.

The API calls this function instead of duplicating its logic.

## 4. Integrating POST

Our POST endpoint now calls:

```python
new_incident = create_single_incident(
    incidents,
    incident_data.rule_name,
    incident_data.severity,
    incident_data.frequency_status,
    incident_data.escalation_status,
    incident_data.occurrence_count
)
```

After creating the incident, the API saves the updated list using `save_incidents()`.

## 5. Pydantic Model for Assignment

We created:

```python
class IncidentAssign(BaseModel):
    assigned_to: str
```

This defines the expected structure of incoming assignment data.

Pydantic validates that `assigned_to` is a string.

## 6. Integrating Incident Assignment

We reused the existing function:

`assign_incident(incidents, incident_id, assigned_to)`

We created the endpoint:

`PUT /incidents/{incident_id}/assign`

Example request:

```json
{
    "assigned_to": "Rahul"
}
```

The endpoint:
1. Receives the incident ID from the URL.
2. Receives the assignee from the request body.
3. Loads existing incidents.
4. Calls `assign_incident()`.
5. Handles an incident-not-found error.
6. Saves the updated incidents.
7. Returns a success response.

## 7. Understanding Timestamps

Different timestamps are expected because they represent different events.

For example:

- `created_at`: When the incident was created.
- `assigned_at`: When someone was assigned.
- `history.timestamp`: When a particular event was recorded.

These timestamps should not necessarily be identical.

## 8. Concepts Learned

| Concept | Meaning |
|---|---|
| Separation of concerns | Dividing responsibilities between modules |
| Modular programming | Organising code into reusable modules |
| Code reuse | Using existing functions instead of duplicating logic |
| Business logic | The actual operations and rules of an application |
| Pydantic | Validates incoming request data |
| API integration | Connecting API endpoints to backend functionality |

## 9. Updated API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/incidents` | Retrieve incidents |
| POST | `/incidents` | Create an incident |
| PUT | `/incidents/{incident_id}/status` | Update status |
| PUT | `/incidents/{incident_id}/assign` | Assign an incident |
| DELETE | `/incidents/{incident_id}` | Delete an incident |

## 10. Commands

Start the server:

```bash
cd ~/projects/log-monitoring-system
source venv/bin/activate
PYTHONPATH=src uvicorn main:app --reload
```

Open Swagger:

`http://127.0.0.1:8000/docs`

Inspect stored incidents:

```bash
cat data/incidents.json
```

**Day 30 Status: COMPLETE**