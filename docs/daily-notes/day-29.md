# Day 29 — Implementing CRUD Operations in FastAPI

## 1. Objective

The objective of Day 29 was to implement the remaining CRUD operations in our Log Monitoring and Incident Management System API.

We implemented:
- GET — Retrieve incidents.
- POST — Create new incidents.
- PUT — Update incident status.
- DELETE — Delete incidents.

## 2. Understanding CRUD

CRUD stands for:

| Operation | HTTP Method | Purpose |
|---|---|---|
| Create | POST | Create a new incident |
| Read | GET | Retrieve incident information |
| Update | PUT | Modify existing incident information |
| Delete | DELETE | Remove an incident |

These four operations form the foundation of most backend applications.

## 3. PUT Endpoint — Updating Incident Status

We implemented:

`PUT /incidents/{incident_id}/status