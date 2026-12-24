import sys
sys.path.append("src")

from incident_manager import (
    save_incidents,
    load_incidents
)


sample_incidents = [
    {
        "incident_id": "INC-001",
        "severity": "CRITICAL",
        "status": "IN_PROGRESS",
        "assigned_to": "Rahul"
    },
    {
        "incident_id": "INC-002",
        "severity": "HIGH",
        "status": "OPEN",
        "assigned_to": None
    }
]


save_incidents(sample_incidents)

loaded_incidents = load_incidents()

print("\n===== LOADED INCIDENTS =====")

for incident in loaded_incidents:
    print(incident)