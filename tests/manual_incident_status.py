import sys
sys.path.append("src")

from incident_manager import create_incidents, update_incident_status, generate_incident_report


test_groups = [
    {
        "rule_name": "Database Failure Detection",
        "severity": "HIGH",
        "frequency_status": "FREQUENT",
        "escalation_status": "ESCALATE",
        "count": 5,
        "events": []
    },
    {
        "rule_name": "Unauthorized Access Detection",
        "severity": "CRITICAL",
        "frequency_status": "NORMAL",
        "escalation_status": "IMMEDIATE",
        "count": 1,
        "events": []
    }
]


incidents = create_incidents(test_groups)

update_incident_status(incidents, "INC-001", "IN_PROGRESS")

update_incident_status(incidents, "INC-002", "RESOLVED")

generate_incident_report(incidents)