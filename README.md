# Self-Hosted Log Monitoring and Incident Management System

## 1. Introduction

The Self-Hosted Log Monitoring and Incident Management System is a Python-based application designed to monitor application logs, detect errors and unusual activities, and manage incidents through a centralized dashboard.

The system collects log data, parses and analyzes log entries, identifies potential issues using rule-based detection, and generates incidents based on detected events.

It provides a FastAPI backend and a web-based dashboard to view, filter, assign, and manage incidents.

## Project Status

The project has completed its core development, including log processing, rule-based detection, incident management, REST API development, and dashboard integration.

Testing, documentation, and deployment preparation are part of the finalisation phase.

## 2. Problem Statement

Application logs contain important information about the health and performance of software systems. However, manually monitoring large volumes of log data can be time-consuming and makes it difficult to identify errors, unusual activities, and recurring issues.

Without a structured incident management process, tracking, prioritising, assigning, and resolving detected problems can become challenging.

This project aims to simplify this process through automated log analysis, rule-based incident detection, and centralised incident management.

## 3. Project Objectives

The main objectives of this project are:

- To collect and monitor application log data.
- To parse and normalise log entries.
- To detect errors and unusual patterns using predefined rules.
- To analyse incidents based on severity and frequency.
- To generate and manage incidents.
- To provide APIs for retrieving and managing incidents.
- To develop a web-based dashboard for monitoring and managing incidents.
- To maintain incident history and persistent storage.

## 4. Key Features

- **Log Collection:** Collects application log data for monitoring.
- **Log Parsing:** Extracts and normalises information from log entries.
- **Rule-Based Detection:** Identifies potential issues using predefined detection rules.
- **Severity Analysis:** Categorises incidents based on severity.
- **Frequency Analysis:** Identifies repeated or frequent occurrences.
- **Incident Management:** Creates, tracks, and manages incidents.
- **Incident Assignment:** Allows incidents to be assigned to responsible individuals.
- **Status Management:** Supports incident status updates.
- **Incident History:** Maintains a record of incident activities.
- **REST API:** Provides endpoints to interact with incident data.
- **Web Dashboard:** Provides an interface to view, search, filter, and manage incidents.
- **JSON Persistence:** Stores incident information in JSON format.

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| Pydantic | Data validation |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| JavaScript | Frontend functionality and API communication |
| JSON | Incident data storage |
| Pytest | Automated testing |
| Git | Version control |
| Linux / WSL | Development environment |
| Uvicorn | Running the FastAPI application |

## 6. System Architecture

The application follows a modular architecture in which different components perform specific responsibilities.

## Dashboard Preview

The web dashboard provides a centralised interface for monitoring incidents, viewing their severity and status, and managing incident assignments.
The dashboard provides an overview of system incidents,
including severity, status, assignment and incident statistics.

<a href="docs/screenshots/dashboard.png">
  <img src="docs/screenshots/dashboard.png" alt="Dashboard Overview" width="800">
</a>

### API Documentation

The backend API documentation is generated using FastAPI
and Swagger UI. It allows developers to explore and test
available API endpoints.

<a href="docs/screenshots/api-documentation.png">
  <img src="docs/screenshots/api-documentation.png" alt="API Documentation" width="800">
</a>

### System Workflow

```text
Application Logs
       |
       v
    Collector
       |
       v
     Parser
       |
       v
 Detection Engine
       |
       v
   Rule Engine
       |
       v
 Incident Manager
       |
       v
  FastAPI Backend
       |
       v
 Frontend Dashboard
       |
       v
 Incident Management
```

### Component Description

- **Collector:** Collects application log data.
- **Parser:** Extracts and normalises log information.
- **Detection Engine:** Identifies errors and unusual patterns.
- **Rule Engine:** Applies predefined conditions to detected events.
- **Incident Manager:** Creates, assigns, updates, and stores incidents.
- **FastAPI Backend:** Provides REST API endpoints.
- **Frontend Dashboard:** Displays incident information and provides management functionality.
- **JSON Storage:** Maintains incident information persistently.



## 7. Project Folder Structure

```text
log-monitoring-system/
│
├── dashboard/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── data/
│   └── incidents.json
│
├── docs/
│   ├── architecture.md
│   ├── concepts.md
│   └── daily-notes/
│
├── logs/
│   ├── alerts.log
│   ├── app.log
│   ├── application.log
│   └── processed_alerts.log
│
├── src/
│   ├── collector.py
│   ├── detector.py
│   ├── error_analyzer.py
│   ├── hourly_analyzer.py
│   ├── incident_manager.py
│   ├── logger_config.py
│   ├── main.py
│   ├── parser.py
│   ├── rule_engine.py
│   ├── spike_detector.py
│   └── time_analyzer.py
│
├── tests/
│   ├── manual_*.py
│   ├── test_api.py
│   ├── test_day38.py
│   └── test_parser.py
│
├── requirements.txt
├── .gitignore
└── README.md

*Note: This is the project's documented structure; additional files may exist depending on the current implementation.*

## 8. Installation and Setup

Follow these steps to set up the project locally.

### Prerequisites

- Python 3 installed.
- Git installed.
- VS Code (recommended).

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project directory:

```bash
cd log-monitoring-system
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

For Linux / WSL:

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

## 9. Running the Application

The application consists of a FastAPI backend and a frontend dashboard.

### Start the Backend

From the project root directory:

```bash
PYTHONPATH=src uvicorn main:app --reload
```

The backend runs at:

`http://127.0.0.1:8000`

### Access API Documentation

FastAPI provides interactive API documentation through Swagger UI.

`http://127.0.0.1:8000/docs`

### Start the Frontend Dashboard

Open a separate terminal:

```bash
cd dashboard
python3 -m http.server 5500
```

Open the dashboard at:

`http://localhost:5500`

## 10. API Endpoints

The application provides the following REST API endpoints:

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Returns the welcome message |
| GET | `/incidents` | Retrieves incidents |
| POST | `/incidents` | Creates a new incident |
| GET | `/incidents/{incident_id}` | Retrieves a specific incident |
| PUT | `/incidents/{incident_id}/status` | Updates incident status |
| PUT | `/incidents/{incident_id}/assign` | Assigns an incident |
| DELETE | `/incidents/{incident_id}` | Deletes an incident |

## 11. Testing

The project uses Pytest for automated testing.

To execute the test suite:

```bash
PYTHONPATH=src pytest tests/ -v
```

The `-v` option displays detailed test results.

### Test Results

The project currently includes 13 automated tests covering:

- API functionality
- Incident management operations
- Log parsing and validation

All 13 automated tests passed during the latest test run.

## 12. Data Storage

The project currently uses JSON-based persistence to store incident information.

Incident records include information such as:

- Incident ID
- Rule name
- Severity
- Frequency
- Escalation status
- Occurrence count
- Assignment information
- Current status
- Incident history

## 13. Future Improvements

The following features can be considered for future development:

- PostgreSQL database integration.
- User authentication and role-based access control.
- Real-time incident notifications.
- Advanced monitoring analytics.
- Docker-based deployment.
- Cloud deployment.
- Improved dashboard visualisations.

These are proposed enhancements and are not claimed as currently implemented.

## 14. Author

Developed as a software engineering project focused on log monitoring, incident detection, backend development, and incident management.