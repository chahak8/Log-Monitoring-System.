# Day 34 — Frontend and Backend Integration

## Objective
Understand how JavaScript communicates with a FastAPI backend and retrieves real incident data.

## 1. Frontend and Backend Communication

The frontend displays information to users.

The backend processes requests and manages application data.

Our architecture:

Frontend Dashboard → FastAPI → Incident Manager → incidents.json

The frontend communicates with the backend using HTTP requests.

## 2. Fetch API

The JavaScript `fetch()` function sends HTTP requests to a server.

Example:

```javascript
fetch("http://127.0.0.1:8000/incidents");
```

It allows the frontend to retrieve information from the backend.

## 3. Async and Await

`async` allows a function to use the `await` keyword.

`await` waits for a Promise to settle before continuing the function.

Example:

```javascript
async function loadIncidents() {
    const response = await fetch(API_URL);
}
```

## 4. JSON Parsing

The backend returns JSON data.

```javascript
const data = await response.json();
```

This parses the JSON response into a JavaScript value, usually an object or array.

To access the incidents array:

```javascript
const incidents = data.incidents;
```

## 5. Response Handling

```javascript
if (!response.ok) {
    throw new Error("Failed to fetch incidents");
}
```

Checks whether the HTTP response indicates success.

## 6. Error Handling

```javascript
try {
    // Code that may produce an error
} catch (error) {
    console.error("Error:", error);
}
```

`try` executes code that might fail.

`catch` handles an error if one occurs.

## 7. CORS

CORS stands for Cross-Origin Resource Sharing.

Browsers restrict certain requests between different origins.

Our frontend runs at:

`http://localhost:5500`

Our backend runs at:

`http://127.0.0.1:8000`

We configure FastAPI's CORSMiddleware to permit requests from our specified frontend origins.

## 8. Displaying Dynamic Data

JavaScript can update HTML elements using:

- `document.getElementById()`
- `textContent`
- `document.createElement()`
- `appendChild()`

We use these methods to calculate incident statistics and generate table rows dynamically.

## 9. Local Development Servers

Backend:

```bash
PYTHONPATH=src uvicorn main:app --reload
```

Frontend:

```bash
python3 -m http.server 5500
```

Frontend address: `http://localhost:5500`

Backend address: `http://127.0.0.1:8000`

## 10. Important Concepts

- `fetch()` communicates with a server.
- `async` and `await` handle asynchronous operations.
- `response.json()` parses JSON data.
- `data.incidents` accesses the incident array.
- CORS controls which origins are allowed to access a resource.
- `try` and `catch` handle errors.
- `textContent` inserts plain text.
- `innerHTML` interprets HTML markup.

## Interview Questions

**Q1. What is Fetch API?**

Fetch API allows JavaScript to make HTTP requests and communicate with servers.

**Q2. What is asynchronous programming?**

It allows operations such as network requests to happen without blocking the entire application while waiting for their completion.

**Q3. What is CORS?**

Cross-Origin Resource Sharing is a browser security mechanism that controls cross-origin access to resources.

**Q4. Why do we use response.json()?**

To parse a JSON response into a JavaScript value.

**Q5. Why do we use try-catch?**

To handle errors and prevent unexpected failures from going unhandled.

## Day 34 Status

Learning and knowledge check completed.

Practical integration and API testing: pending successful backend startup and dashboard verification.