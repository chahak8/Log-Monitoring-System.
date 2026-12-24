# Day 40 — Application Reliability, Error Handling & Logging

## 1. Application Reliability

Application reliability refers to the ability of software to perform its intended functions consistently and handle errors appropriately.

A reliable application should:
- Perform its expected functions correctly.
- Handle unexpected situations.
- Avoid unnecessary crashes.
- Provide meaningful error messages.
- Maintain consistent performance.

**Example:** Our Incident Management System should retrieve incidents, update their status and assign responsibilities without unexpected failures.

## 2. Errors vs Exceptions

### Error
An error is a problem that causes software to behave differently from what is expected.

### Exception
An exception is an event raised during program execution that interrupts the normal flow of execution.

Examples:
- `ValueError`
- `ZeroDivisionError`
- `FileNotFoundError`

An exception can be handled using try and except blocks.

## 3. Exception Handling in Python

Exception handling allows us to manage unexpected situations without immediately terminating the program.

### try

Contains code that might raise an exception.

### except

Handles the exception if it occurs.

### else

Executes when no exception occurs in the try block.

### finally

Executes whether an exception occurs or not.

Example:

```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number

except ValueError:
    print("Please enter a valid number.")

except ZeroDivisionError:
    print("Number cannot be zero.")

else:
    print("Result:", result)

finally:
    print("Program execution completed.")
```

## 4. HTTPException in FastAPI

`HTTPException` is used to return an HTTP error response when something goes wrong while processing a request.

Import:

```python
from fastapi import HTTPException
```

Example:

```python
raise HTTPException(
    status_code=404,
    detail="Incident not found"
)
```

This tells the client that the requested incident does not exist.

### Important HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 301 | Moved Permanently |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 422 | Unprocessable Entity |
| 500 | Internal Server Error |

HTTP status code categories:

- 1xx: Informational
- 2xx: Success
- 3xx: Redirection
- 4xx: Client errors
- 5xx: Server errors

## 5. Logging

Logging is the process of recording events, activities, warnings and errors occurring inside an application.

Companies use logging to:
- Monitor application activities.
- Identify errors.
- Investigate unexpected behaviour.
- Maintain an activity history.
- Understand application performance.

### Logging Levels

| Level | Purpose |
|---|---|
| DEBUG | Detailed debugging information |
| INFO | Normal application activities |
| WARNING | Something unusual that may require attention |
| ERROR | An operation has failed |
| CRITICAL | A serious failure that may affect the entire application |

## 6. Python Logging Module

Python provides a built-in module called `logging`.

We use it to record application events.

### Creating logger_config.py

Location:

`src/logger_config.py`

Code:

```python
import logging
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "application.log"

logger = logging.getLogger("incident_api")
logger.setLevel(logging.INFO)

if not logger.handlers:

    file_handler = logging.FileHandler(LOG_FILE)

    console_handler = logging.StreamHandler()

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
```

### Understanding the code

- `import logging`: Imports Python's logging module.
- `Path`: Helps manage file and directory paths.
- `PROJECT_ROOT`: Identifies our project directory.
- `LOG_DIR`: Identifies the logs folder.
- `mkdir(exist_ok=True)`: Creates the logs directory if it doesn't already exist.
- `FileHandler`: Writes logs into a file.
- `StreamHandler`: Displays logs in the terminal.
- `Formatter`: Defines how each log message appears.
- `getLogger()`: Creates or retrieves a named logger.
- `setLevel(logging.INFO)`: Sets the minimum logging level to INFO.

## 7. Connecting Logging to FastAPI

Inside `src/main.py`, import the logger:

```python
from logger_config import logger
```

Inside the home endpoint:

```python
@app.get("/")
def home():

    logger.info("Home endpoint accessed")

    return {
        "message": "Welcome to the Incident Management System API"
    }
```

Inside the GET incidents endpoint:

```python
logger.info("Fetching incidents")

incidents = load_incidents()

logger.info("Incidents fetched successfully")
```

These statements record activity whenever the endpoints are accessed.

## 8. Understanding Our Two Log Files

Our project has two different purposes for logging.

### app.log

Contains sample application logs that our monitoring system reads, parses and analyses.

### application.log

Contains logs generated by our own Incident Management System.

We keep them separate so that our monitoring input data is not mixed with the monitoring system's own operational logs.

## 9. Running and Testing Logging

Start the backend:

```bash
cd ~/projects/log-monitoring-system

source venv/bin/activate

PYTHONPATH=src uvicorn main:app --reload
```

Open another terminal and test:

```bash
curl http://127.0.0.1:8000/
```

Check the generated log file:

```bash
cat logs/application.log
```

You should see recorded application events.

## 10. FileHandler vs StreamHandler

| FileHandler | StreamHandler |
|---|---|
| Writes logs into a file | Displays logs in a stream, usually the terminal |
| Maintains a persistent record | Useful for immediate monitoring |
| Used for application.log | Used for console output |

Our project uses both.

## 11. REST API in Our Project

REST stands for Representational State Transfer.

We use REST APIs to allow our frontend dashboard and FastAPI backend to communicate.

Our dashboard sends HTTP requests, and the backend processes them and returns JSON responses.

| Method | Purpose | Project Example |
|---|---|---|
| GET | Retrieve data | Fetch incidents |
| POST | Create data | Create an incident |
| PUT | Update data | Update status or assignment |
| DELETE | Delete data | Delete an incident |

Our API endpoints include:

- GET `/incidents`
- POST `/incidents`
- GET `/incidents/{incident_id}`
- PUT `/incidents/{incident_id}/status`
- PUT `/incidents/{incident_id}/assign`
- DELETE `/incidents/{incident_id}`

The frontend uses JavaScript's `fetch()` function to communicate with the backend.

The backend returns JSON, which the frontend uses to update the dashboard.

## 12. Important Interview Questions

1. What is application reliability?
2. What is the difference between an error and an exception?
3. What is the purpose of try and except?
4. What is the difference between else and finally?
5. What is HTTPException in FastAPI?
6. What is logging?
7. Explain the different logging levels.
8. What is a log file?
9. Why do we maintain separate app.log and application.log files?
10. What is the difference between FileHandler and StreamHandler?
11. Why do we use logger.info() inside API endpoints?
12. Which logging level should be used when an incident fails to save?
13. What is a REST API?
14. How does our frontend communicate with our backend?

## Day 40 Completion Checklist

- [ ] Understand application reliability.
- [ ] Understand errors and exceptions.
- [ ] Practise try, except, else and finally.
- [ ] Understand HTTPException.
- [ ] Understand HTTP status codes.
- [ ] Understand logging levels.
- [ ] Create logger_config.py.
- [ ] Connect the logger with main.py.
- [ ] Generate application.log.
- [ ] Verify logs in the terminal and file.
- [ ] Complete the knowledge check.