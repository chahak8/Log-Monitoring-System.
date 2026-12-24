# Day 39 — API Testing & Edge Cases

## 1. Objective

The objective of Day 39 was to understand API testing and learn how to test FastAPI endpoints using pytest and TestClient.

Topics covered:
- API test cases
- HTTP status codes
- FastAPI TestClient
- Automated API testing
- Testing successful requests
- Testing invalid requests
- Edge cases
- Swagger API testing

## 2. API Test Cases

An API test case is a set of conditions and steps used to verify whether an API endpoint behaves as expected.

Examples:

| Test | Expected Result |
|---|---|
| GET /incidents | 200 OK |
| POST with valid data | Successful creation |
| POST with invalid severity | 422 |
| GET nonexistent incident | 404 |
| PUT with valid status | Successful update |

## 3. HTTP Status Codes

HTTP status codes indicate the result of an HTTP request.

| Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 422 | Unprocessable Entity |
| 500 | Internal Server Error |

Important distinctions:

- 404: The requested resource does not exist.
- 422: Request data failed validation.
- 500: An unexpected server-side error occurred.

## 4. FastAPI TestClient

TestClient is a testing utility used to send requests to FastAPI applications programmatically.

Example:

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)
```

It allows developers to test API endpoints without manually opening a browser or starting a separate Uvicorn server.

## 5. Sending API Requests

GET request:

```python
response = client.get("/incidents")
```

This sends a GET request to retrieve incidents.

Checking status code:

```python
assert response.status_code == 200
```

This verifies that the endpoint returned a successful response.

## 6. JSON Response

```python
data = response.json()
```

The `json()` method converts the JSON response into a Python object, such as a dictionary or list.

Example:

```python
assert "incidents" in data
```

This checks whether the response contains the incidents key.

## 7. Testing Invalid Inputs

Example:

```python
response = client.post(
    "/incidents",
    json={
        "rule_name": "Test Failure",
        "severity": "BANANA",
        "frequency_status": "NORMAL",
        "escalation_status": "NORMAL",
        "occurrence_count": 1
    }
)

assert response.status_code == 422
```

The application rejects BANANA because it is not an accepted severity.

## 8. Testing Missing Resources

Example:

```python
response = client.get("/incidents/INC-999999")

assert response.status_code == 404
```

This verifies that the API correctly handles nonexistent incident IDs.

## 9. Edge Cases

An edge case is an unusual or boundary condition that may cause unexpected behaviour.

Examples in our project:

- Requesting a nonexistent incident ID.
- Providing an empty assignee name.
- Providing invalid severity.
- Requesting incidents when the list is empty.
- Providing missing required fields.

Testing edge cases helps improve application reliability.

## 10. Swagger vs Pytest

| Swagger | Pytest |
|---|---|
| Interactive API testing interface | Automated testing framework |
| Requests are generally triggered manually | Requests are triggered through test code |
| Useful for exploring endpoints | Useful for repeatable tests |
| Runs through the API server | TestClient can test the application directly |

Swagger is available at:

`http://127.0.0.1:8000/docs`

## 11. Important Technical Concepts

| Concept | Meaning |
|---|---|
| API Test Case | Conditions used to test an API feature |
| HTTP Status Code | Indicates the result of an HTTP request |
| TestClient | Utility for testing FastAPI applications |
| response.status_code | Returns the HTTP status code |
| response.json() | Converts JSON response into a Python object |
| Edge Case | Unusual or boundary situation |
| Automated API Testing | Testing API behaviour using code |

## 12. Day 39 Outcome

Learned how to test API endpoints programmatically, verify HTTP status codes, reject invalid input, handle nonexistent resources and identify edge cases.

The goal is to ensure that the Incident Management System behaves correctly under both normal and unusual conditions.