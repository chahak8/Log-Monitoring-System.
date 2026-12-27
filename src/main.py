import os
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Literal
from datetime import datetime
from logger_config import logger

from incident_manager import load_incidents, save_incidents, update_incident_status, create_single_incident, assign_incident

APP_ENV = os.getenv("APP_ENV", "development")

DEBUG = APP_ENV == "development"

app = FastAPI(
    title="Log Monitoring and Incident Management System",
    description="API for managing and monitoring system incidents",
    version="1.0.0", 
    debug=DEBUG
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define the structure of incoming incident data
class IncidentCreate(BaseModel):
    rule_name: str
    severity: Literal["CRITICAL", "HIGH", "WARNING", "INFO"]
    frequency_status: Literal["NORMAL", "REPEATED", "FREQUENT"]
    escalation_status: Literal["NORMAL", "REVIEW", "ESCALATE", "IMMEDIATE"]
    occurrence_count: int
    
class IncidentStatusUpdate(BaseModel):
    status: Literal["OPEN", "IN_PROGRESS", "RESOLVED", "CLOSED"]
    
class IncidentAssign(BaseModel):
    assigned_to: str

@app.get("/")
def home():

    logger.info("Home endpoint accessed")

    return {
        "message": "Welcome to the Incident Management System API"
    }

@app.get("/incidents")
def get_all_incidents(
    severity: str | None = None,
    status: str | None = None,
    assigned_to: str | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    sort_by: Literal["created_at", "severity", "status"] | None = None,
    order: Literal["asc", "desc"] = "asc"
):
    logger.info("Fetching incidents")
    incidents = load_incidents()
    logger.info("Incidents fetched successfully")

    # Filtering by severity
    if severity:
        incidents = [
            incident
            for incident in incidents
            if incident.get("severity", "").upper() == severity.upper()
        ]

    # Filtering by status
    if status:
        incidents = [
            incident
            for incident in incidents
            if incident.get("status", "").upper() == status.upper()
        ]

    # Filtering by assigned person
    if assigned_to:
        incidents = [
            incident
            for incident in incidents
            if (incident.get("assigned_to") or "").lower()
            == assigned_to.lower()
        ]

    # Sorting
    if sort_by:
        incidents = sorted(
            incidents,
            key=lambda incident: str(incident.get(sort_by) or "").lower(),
            reverse=(order == "desc")
        )

    # Count matching incidents before pagination
    total_incidents = len(incidents)

    # Pagination
    paginated_incidents = incidents[skip:skip + limit]

    return {
        "total": total_incidents,
        "skip": skip,
        "limit": limit,
        "incidents": paginated_incidents
    }
    
@app.post("/incidents")
def create_new_incident(incident_data: IncidentCreate):

    incidents = load_incidents()

    new_incident = create_single_incident(
        incidents,
        incident_data.rule_name,
        incident_data.severity,
        incident_data.frequency_status,
        incident_data.escalation_status,
        incident_data.occurrence_count
    )

    save_incidents(incidents)

    return {
        "message": "Incident created successfully",
        "incident": new_incident
    }

@app.put("/incidents/{incident_id}/status")
def update_incident(
    incident_id: str,
    status_data: IncidentStatusUpdate
):

    incidents = load_incidents()

    success = update_incident_status(
        incidents,
        incident_id,
        status_data.status
    )

    if not success:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    save_incidents(incidents)

    return {
        "message": "Incident status updated successfully",
        "incident_id": incident_id,
        "new_status": status_data.status
    }
    

@app.get("/incidents/{incident_id}")
def get_incident_by_id(incident_id: str):

    incidents = load_incidents()

    for incident in incidents:
        if incident["incident_id"] == incident_id:
            return incident

    raise HTTPException(
        status_code=404,
        detail="Incident not found"
    )
    
    
@app.put("/incidents/{incident_id}/assign")
def assign_incident_api(
    incident_id: str,
    assignment_data: IncidentAssign
):

    incidents = load_incidents()

    success = assign_incident(
        incidents,
        incident_id,
        assignment_data.assigned_to
    )

    if not success:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    save_incidents(incidents)

    return {
        "message": "Incident assigned successfully",
        "incident_id": incident_id,
        "assigned_to": assignment_data.assigned_to
    }

@app.delete("/incidents/{incident_id}")
def delete_incident(incident_id: str):

    incidents = load_incidents()

    updated_incidents = [
        incident
        for incident in incidents
        if incident["incident_id"] != incident_id
    ]

    if len(updated_incidents) == len(incidents):
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    save_incidents(updated_incidents)

    return {
        "message": "Incident deleted successfully",
        "incident_id": incident_id
    }
    
    #cd ~/projects/log-monitoring-system
    #source venv/bin/activate 
    #PYTHONPATH=src uvicorn main:app --reload