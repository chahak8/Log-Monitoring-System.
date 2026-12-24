import json
import os

def generate_incident_id(index):
    return f"INC-{index:03d}"

from datetime import datetime

def create_incidents(grouped_incidents):

    incidents = []

    for index, group in enumerate(grouped_incidents, start=1):

        incident = {

            "incident_id": generate_incident_id(index),

            "rule_name": group["rule_name"],

            "severity": group["severity"],

            "frequency_status": group["frequency_status"],

            "escalation_status": group["escalation_status"],

            "occurrence_count": group["count"],

            "status": "OPEN",

            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

            "events": group["events"],
            
            "assigned_to": None,
            
            "assigned_at": None,
            
            "history": []

        }
        add_incident_history(
            incident,
            "CREATED",
            {"status": "OPEN"}
        )
        
        incidents.append(incident)
        
    return incidents

def create_single_incident(incidents, rule_name, severity,
                           frequency_status, escalation_status,
                           occurrence_count):

    highest_id = 0

    for incident in incidents:
        current_id = int(incident["incident_id"].split("-")[1])
        highest_id = max(highest_id, current_id)

    new_id = highest_id + 1
    incident_id = f"INC-{new_id:03d}"

    new_incident = {
        "incident_id": incident_id,
        "rule_name": rule_name,
        "severity": severity,
        "frequency_status": frequency_status,
        "escalation_status": escalation_status,
        "occurrence_count": occurrence_count,
        "status": "OPEN",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "assigned_to": None,
        "assigned_at": None,
        "history": [],
        "events": []
    }

    add_incident_history(
        new_incident,
        "CREATED",
        {"status": "OPEN"}
    )

    incidents.append(new_incident)

    return new_incident

def generate_incident_report(incidents):

    print("\n===== INCIDENT REGISTER =====")

    if not incidents:

        print("No incidents available.")
        return

    for incident in incidents:

        print("\nIncident ID:", incident["incident_id"])

        print("Rule:", incident["rule_name"])

        print("Severity:", incident["severity"])

        print("Frequency:", incident["frequency_status"])

        print("Escalation:", incident["escalation_status"])

        print("Occurrences:", incident["occurrence_count"])

        print("Status:", incident["status"])

        print("Created At:", incident["created_at"])
        
        print("Assigned To:", incident["assigned_to"])
        
        print("Assigned At:", incident["assigned_at"])

        print("-----------------------------")
        
VALID_STATUSES = {
    "OPEN",
    "IN_PROGRESS",
    "RESOLVED",
    "CLOSED"
}

def update_incident_status(incidents, incident_id, new_status):

    new_status = new_status.upper()

    if new_status not in VALID_STATUSES:
        print("Invalid incident status.")
        return False

    for incident in incidents:

        if incident["incident_id"] == incident_id:

            old_status = incident["status"]

            incident["status"] = new_status
            
            add_incident_history(
                 incident,
                 "STATUS_UPDATED",
                 {
                  "old_status": old_status,
                  "new_status": new_status
                 }
)

            print("Incident", incident_id, "updated successfully.")
            print("Previous status:", old_status)
            print("New status:", new_status)

            return True

    print("Incident not found.")
    return False

def assign_incident(incidents, incident_id, assigned_to):

    for incident in incidents:

        if incident["incident_id"] == incident_id:

            incident["assigned_to"] = assigned_to

            incident["assigned_at"] = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            print("Incident assigned successfully.")
            print("Assigned to:", assigned_to)
            print("Assigned at:", incident["assigned_at"])
            
            add_incident_history(
                  incident, 
                  "ASSIGNED",
                  {"assigned_to": assigned_to}
            )

            return True

    print("Incident not found.")
    return False

def add_incident_history(incident, action, details=None):

    if "history" not in incident:
        incident["history"] = []

    history_entry = {
        "action": action,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "details": details
    }

    incident["history"].append(history_entry)
    
def generate_incident_history_report(incidents, incident_id):

    for incident in incidents:

        if incident["incident_id"] == incident_id:

            print("\n===== INCIDENT HISTORY =====")
            print("Incident ID:", incident_id)

            for entry in incident["history"]:

                print("\nAction:", entry["action"])
                print("Timestamp:", entry["timestamp"])
                print("Details:", entry["details"])

            return

    print("Incident not found.")
    
def save_incidents(incidents):

    os.makedirs("data", exist_ok=True)

    with open("data/incidents.json", "w") as file:

        json.dump(incidents, file, indent=4)

    print("Incidents saved successfully.")
    
def load_incidents():

    if not os.path.exists("data/incidents.json"):
        return []

    with open("data/incidents.json", "r") as file:

        incidents = json.load(file)

    return incidents
        
    
