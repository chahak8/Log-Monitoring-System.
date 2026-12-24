# Day 38 — Software Testing, Debugging & Reliability

## 1. Objective

The objective of Day 38 was to understand software testing and debugging and introduce automated testing using pytest.

Topics covered:
- Software testing
- Manual testing
- Automated testing
- Unit testing
- Integration testing
- API testing
- Assertions
- Pytest
- Debugging

## 2. Software Testing

Software testing is the process of evaluating an application to identify errors and verify that it meets its expected requirements.

Importance:
- Identifies bugs.
- Improves software reliability.
- Verifies application functionality.
- Prevents incorrect results.
- Helps maintain software quality.

## 3. Debugging

Debugging is the process of identifying, investigating and fixing errors in software.

Example:
A ZeroDivisionError occurs when a program attempts to divide a number by zero.

Debugging involves finding the cause and correcting the code.

## 4. Manual Testing

Manual testing is performed by a person who manually checks whether an application works correctly.

Example:
- Opening the dashboard.
- Searching for an incident.
- Updating incident status.
- Checking whether the changes appear correctly.

## 5. Automated Testing

Automated testing uses code or testing tools to execute tests and verify application behaviour.

It reduces repetitive manual work and allows tests to be executed consistently.

## 6. Unit Testing

Unit testing checks individual functions or components independently.

Example:
Testing a function that calculates the total number of incidents.

## 7. Integration Testing

Integration testing checks whether multiple components work together correctly.

In our project, this includes:
- Frontend sending an API request.
- FastAPI receiving the request.
- Incident manager processing the request.
- Storage saving updated information.
- Frontend displaying the updated data.

## 8. API Testing

API testing verifies whether API endpoints behave as expected.

Examples:
- GET /incidents
- POST /incidents
- PUT /incidents/{incident_id}/status
- DELETE /incidents/{incident_id}

Swagger is available at `/docs` for interactive API testing.

## 9. Assertions in Python

An assertion checks whether a condition is true.

Example:

```python
assert 5 == 5
```

The assertion passes because the condition is true.

If the condition is false, Python raises an AssertionError.

## 10. Pytest

Pytest is a Python framework used for automated testing.

Example:

```python
def add(a, b):
    return a + b

def test_add():
    assert add(5, 3) == 8
```

Run the test using:

```bash
pytest tests/test_day38.py -v
```

The `-v` option displays verbose test results.

## 11. Common Python Errors

| Error | Meaning |
|---|---|
| SyntaxError | Incorrect syntax |
| NameError | Undefined variable or name |
| TypeError | Inappropriate operation for a type |
| KeyError | Missing dictionary key |
| IndexError | Invalid list index |
| ZeroDivisionError | Division by zero |
| ImportError | Problem importing a module |

## 12. Day 38 Outcome

Introduced automated testing using pytest and learned the difference between testing individual components, testing multiple components together, and debugging software errors.