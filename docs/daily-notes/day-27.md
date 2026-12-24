# Day 27 — Persistent Incident Storage

## 1. Objective

Previously, our incidents existed only while the Python program was running.

Today, we implemented persistent storage using JSON so incident information remains available even after the program terminates.

## 2. What is RAM?

RAM stands for Random Access Memory.

- It temporarily stores data while a program runs.
- When the program stops, its temporary data is lost.
- This is why we need permanent storage.

## 3. What is JSON?

JSON stands for JavaScript Object Notation.

It is a lightweight format used to store and exchange structured data.

Example:

```json
{
    "incident_id": "INC-001",
    "severity": "CRITICAL",
    "status": "IN_PROGRESS",
    "assigned_to": "Rahul"
}
```

JSON can store:
- Strings
- Numbers
- Booleans
- Lists
- Dictionaries (as JSON objects)
- None (as JSON null)

## 4. Project Directory

We created:

```text
log-monitoring-system/
│
├── data/
│   └── incidents.json
│
├── src/
│   └── incident_manager.py
│
└── tests/
    └── test_incident_storage.py
```

The `data` folder stores persistent incident information.

## 5. Required Imports

```python
import json
import os
```

- `json`: Converts Python data into JSON and JSON back into Python.
- `os`: Helps interact with the operating system, including directories and files.

## 6. Saving Incidents

```python
def save_incidents(incidents):
    os.makedirs("data", exist_ok=True)

    with open("data/incidents.json", "w") as file:
        json.dump(incidents, file, indent=4)

    print("Incidents saved successfully.")
```

### Important concepts

**`os.makedirs("data", exist_ok=True)`**

Creates the data directory if it doesn't exist.

`exist_ok=True` prevents an error if the directory already exists.

**`with open()`**

Opens a file and automatically closes it after the block finishes.

**`"w"`**

Write mode. Creates a file if necessary and overwrites existing content.

**`json.dump(incidents, file, indent=4)`**

Converts Python data into JSON and writes it into the file.

`indent=4` makes the JSON easier to read using four-space indentation.

## 7. Loading Incidents

```python
def load_incidents():
    if not os.path.exists("data/incidents.json"):
        return []

    with open("data/incidents.json", "r") as file:
        incidents = json.load(file)

    return incidents
```

### Important concepts

**`os.path.exists()`**

Checks whether a particular file or directory exists.

**`return []`**

If the JSON file doesn't exist, return an empty list instead of trying to open a missing file.

**`"r"`**

Read mode. Opens an existing file to read its contents.

**`json.load(file)`**

Reads JSON data and converts it back into Python objects.

## 8. Difference Between dump() and load()

| Function | Purpose |
|---|---|
| `json.dump()` | Python data → JSON file |
| `json.load()` | JSON file → Python data |

Remember:

- `dump` = save.
- `load` = retrieve.

## 9. Testing

We created `tests/test_incident_storage.py`.

Commands:

```bash
python3 tests/test_incident_storage.py
```

Inspect the saved file:

```bash
cat data/incidents.json
```

Test loading in a fresh Python process:

```bash
python3 -c "from sys import path; path.append('src'); from incident_manager import load_incidents; print(load_incidents())"
```

The data was successfully saved and retrieved.

## 10. What We Learned

- Temporary memory versus permanent storage.
- JSON serialization and deserialization.
- File handling in Python.
- Reading and writing files.
- Creating directories using `os`.
- Checking whether files exist.
- Persisting incident records beyond a program's execution.

## 11. Important Project Limitation

We have implemented and tested saving and loading, but these functions are not yet automatically connected to every incident operation.

We will integrate persistent storage into the complete application as we develop the backend.

**Day 27 Status: COMPLETED**