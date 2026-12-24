import sys
sys.path.append("src")

from incident_manager import (
    create_incidents,
    assign_incident,
    update_incident_status,
    generate_incident_history_report
)

test_groups = [
    {
        "rule_name": "Database Failure Detection",
        "severity": "HIGH",
        "frequency_status": "FREQUENT",
        "escalation_status": "ESCALATE",
        "count": 5,
        "events": []
    }
]


incidents = create_incidents(test_groups)

assign_incident(incidents, "INC-001", "Rahul")

update_incident_status(
    incidents,
    "INC-001",
    "IN_PROGRESS"
)

assign_incident(incidents, "INC-001", "Priya")

update_incident_status(
    incidents,
    "INC-001",
    "RESOLVED"
)

generate_incident_history_report(incidents, "INC-001")