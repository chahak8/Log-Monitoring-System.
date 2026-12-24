# Day 28 — Introduction to Backend APIs and FastAPI

## 1. Objective

The objective was to introduce backend APIs and connect our existing Log Monitoring and Incident Management System to a FastAPI backend.

We learned how applications communicate, how APIs receive requests, validate data, execute backend functions and return responses.

## 2. What is an API?

API stands for Application Programming Interface.

An API allows two software applications to communicate with each other.

Example:

When a user clicks a button on a frontend, the frontend sends a request to the backend through an API.

The backend processes the request and sends a response.

### Basic architecture

Frontend → API → Python Backend → JSON Storage

The response travels back to the frontend.

## 3. Important API Terminology

**Client:** The application that sends a request.

**Server:** The system that receives and processes requests.

**Endpoint:** A specific URL where an API can be accessed.

Examples:
- `/`
- `/incidents`

**HTTP:** A communication protocol that defines how requests and responses are exchanged.

**Request:** A message sent by the client to the server.

**Response:** The result sent back by the server.

## 4. HTTP Methods

| Method | Purpose |
|---|---|
| GET | Retrieve data |
| POST | Create data |
| PUT | Update existing data |
| DELETE | Remove data |

Examples in our project:

- GET `/incidents` — Retrieve incidents.
- POST `/incidents` — Create an incident.
- PUT `/incidents/INC-001/status` — Update incident status.
- DELETE `/incidents/INC-001` — Delete an incident.

## 5. FastAPI

FastAPI is a Python framework used to build APIs.

We installed it inside our virtual environment.

```bash
pip install "fastapi[standard]"
```

We also learned about Uvicorn.

**Uvicorn:** An ASGI server that runs our FastAPI application and handles HTTP communication.

## 6. Our First FastAPI Application

File: `src/main.py`

```python
from fastapi import FastAPI

app = FastAPI(
    title="Log Monitoring and Incident Management System",
    description="API for managing and monitoring system incidents",
    version="1.0.0"
)
```

`FastAPI()` creates our application.

`app` stores the application instance.

## 7. GET Endpoint

```python
@app.get("/")
def home():
    return {
        "message": "Welcome to the Incident Management System API"
    }
```

- `@app.get("/")` registers a GET endpoint.
- `home()` executes when the endpoint is requested.
- `return` sends the response.

## 8. GET All Incidents

```python
from incident_manager import load_incidents

@app.get("/incidents")
def get_all_incidents():
    incidents = load_incidents()
    return incidents
```

This endpoint retrieves incidents from JSON storage and returns them.

## 9. POST Endpoint

POST is used to create new resources.

We created a Pydantic model:

```python
from pydantic import BaseModel
from typing import Literal

class IncidentCreate(BaseModel):
    rule_name: str
    severity: Literal["CRITICAL", "HIGH", "WARNING", "INFO"]
    frequency_status: Literal["NORMAL", "REPEATED", "FREQUENT"]
    escalation_status: Literal["NORMAL", "REVIEW", "ESCALATE", "IMMEDIATE"]
    occurrence_count: int
```

### What is Pydantic?

Pydantic validates incoming data according to the model we define.

- `str` expects a string.
- `int` expects an integer.
- `Literal` restricts a field to specific allowed values.
- `BaseModel` provides the structure for our data model.

If invalid data is provided, FastAPI rejects the request before executing the endpoint function.

### POST endpoint

```python
@app.post("/incidents")
def create_new_incident(incident_data: IncidentCreate):
    # Create incident
    # Save incident
    # Return response
```

Our completed implementation:
- Loads existing incidents.
- Generates a new incident ID.
- Creates an incident dictionary.
- Sets its initial status to OPEN.
- Adds a CREATED history entry.
- Saves the incident using `save_incidents()`.
- Returns a success response.

## 10. Request and Response

Example request:

```json
{
    "rule_name": "Disk Failure Detection",
    "severity": "HIGH",
    "frequency_status": "REPEATED",
    "escalation_status": "REVIEW",
    "occurrence_count": 3
}
```

Example response:

```json
{
    "message": "Incident created successfully",
    "incident_id": "INC-004"
}
```

The frontend needs the response to know whether an operation succeeded.

## 11. HTTP Status Codes

| Code | Meaning |
|---|---|
| 200 | Successful request |
| 201 | Resource created |
| 400 | Bad request |
| 404 | Resource not found |
| 422 | Validation error |
| 500 | Internal server error |

## 12. JSON

JSON stands for JavaScript Object Notation.

It is a format used to exchange structured data between applications.

Example:

```json
{
    "incident_id": "INC-001",
    "severity": "HIGH",
    "status": "OPEN"
}
```

FastAPI automatically converts Python dictionaries into JSON responses.

## 13. Swagger UI

Swagger UI allows us to test our API without creating a frontend.

We accessed:

```text
http://127.0.0.1:8000/docs
```

We tested:
- GET `/`
- GET `/incidents`
- POST `/incidents`

## 14. Important Commands

Activate virtual environment:

```bash
source venv/bin/activate
```

Start the server:

```bash
PYTHONPATH=src uvicorn main:app --reload
```

View JSON storage:

```bash
cat data/incidents.json
```

## 15. Day 28 Key Takeaways

1. APIs allow applications to communicate.
2. FastAPI helps us build APIs using Python.
3. Uvicorn runs our FastAPI application.
4. GET retrieves information.
5. POST creates information.
6. Pydantic validates incoming data.
7. JSON is used to exchange structured information.
8. Swagger UI helps us test API endpoints.
9. Backend responses communicate the result of an operation.

**Day 28 completed: Introduction to Backend APIs and FastAPI.**