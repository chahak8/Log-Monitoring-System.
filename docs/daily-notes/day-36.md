# Day 36 — Incident Management Through Dashboard

## Objective
Implement incident status updates and assignment functionality through the frontend dashboard using FastAPI PUT endpoints.

## 1. HTTP Methods

| Method | Purpose |
|---|---|
| GET | Retrieve data |
| POST | Create new data |
| PUT | Update existing data |
| DELETE | Delete data |

## 2. PUT Request

PUT is used to update an existing resource.

Our project uses two PUT endpoints:

**Update incident status:**

`PUT /incidents/{incident_id}/status`

Request body:

```json
{
    "status": "IN_PROGRESS"
}
```

**Assign an incident:**

`PUT /incidents/{incident_id}/assign`

Request body:

```json
{
    "assigned_to": "Rahul"
}
```

## 3. JSON.stringify()

Converts a JavaScript value into a JSON string.

Example:

```javascript
JSON.stringify({
    status: "IN_PROGRESS"
});
```

## 4. HTTP Headers

```javascript
headers: {
    "Content-Type": "application/json"
}
```

Tells the backend that the request body contains JSON data.

## 5. Request Body

The body contains the information being sent to the backend.

Example:

```javascript
body: JSON.stringify({
    assigned_to: assignedTo.trim()
})
```

## 6. trim()

Removes unnecessary whitespace from the beginning and end of a string.

Example:

`"  Rahul  "` becomes `"Rahul"`.

## 7. encodeURIComponent()

Encodes a value so it can safely be included in a URL.

Used when passing an incident ID as part of an API endpoint.

## 8. Event Listeners

Event listeners detect user interactions.

Example:

```javascript
statusButton.addEventListener("click", () => {
    updateStatus(incident.incident_id, statusSelect.value);
});
```

When the user clicks Update, JavaScript calls the status update function.

## 9. Refreshing Incident Data

After updating an incident:

```javascript
await loadIncidents();
```

This fetches the latest incident information from the backend.

The backend remains the source of truth.

## 10. Frontend and Backend State

Frontend state represents the data currently held by the dashboard.

Backend data represents the application's stored information.

When an incident is updated, the change must be sent to the backend so it can be saved.

## 11. Project Architecture

User Action → JavaScript Event Listener → PUT Request → FastAPI → Incident Manager → incidents.json → Updated Dashboard.

## Interview Questions

**Q1. Difference between GET, POST and PUT?**

GET retrieves data, POST creates data, and PUT updates an existing resource.

**Q2. What is JSON.stringify()?**

It converts a JavaScript value into a JSON string.

**Q3. What is Content-Type?**

It is an HTTP header that specifies the media type of the request body.

**Q4. Why use loadIncidents() after an update?**

To retrieve the latest backend data and refresh the dashboard.

**Q5. What does trim() do?**

Removes whitespace from the beginning and end of a string.

**Q6. Why include an incident ID in the URL?**

To identify the specific incident being updated.

## Day 36 Status

Completed:
- Status update functionality
- Incident assignment functionality
- PUT requests
- JSON request bodies
- HTTP headers
- Event listeners
- Backend refresh
- Interview preparation