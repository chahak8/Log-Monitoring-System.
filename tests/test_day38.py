def test_incident_severity():
    incident = {
        "incident_id": "INC-002",
        "severity": "CRITICAL"
    }

    assert incident["severity"] == "CRITICAL"
    
def test_incident_assignment():
    incident = {
        "incident_id": "INC-003",
        "assigned_to": "Rahul"
    }

    assert incident["assigned_to"] == "Rahul"

def test_incident_status():
    incident = {
        "incident_id": "INC-001",
        "status": "OPEN"
    }

    assert incident["status"] == "OPEN"