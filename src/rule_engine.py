from incident_manager import create_incidents, generate_incident_report

DETECTION_RULES = [

    {
        "patterns": [
            "unauthorized access",
            "unauthorized login",
            "access denied"
        ],
        "rule_name": "Unauthorized Access Detection",
        "severity": "CRITICAL"
    },

    {
        "patterns": [
            "database connection failed",
            "unable to connect to database",
            "database server connection lost"
        ],
        "rule_name": "Database Failure Detection",
        "severity": "HIGH"
    },

    {
        "patterns": [
            "disk space full",
            "disk storage exhausted",
            "no space left on device"
        ],
        "rule_name": "Disk Space Detection",
        "severity": "HIGH"
    },

    {
        "patterns": [
            "high memory usage",
            "memory usage critical",
            "memory limit exceeded"
        ],
        "rule_name": "Memory Usage Detection",
        "severity": "WARNING"
    },

    {
        "patterns": [
            "high cpu usage",
            "cpu usage critical",
            "processor overload"
        ],
        "rule_name": "CPU Usage Detection",
        "severity": "WARNING"
    }

]

SEVERITY_PRIORITY = {

    "CRITICAL": 1,
    "HIGH": 2,
    "WARNING": 3,
    "INFO": 4

}

def detect_rule_matches(parsed_logs):

    detected_events = []

    for log in parsed_logs:

        message = log["message"].lower()

        for rule in DETECTION_RULES:

            matched=any(pattern in message for pattern in rule["patterns"])
            
            if matched:

                detected_events.append({

                    "date": log["date"],
                    "time": log["time"],
                    "rule_name": rule["rule_name"],
                    "severity": rule["severity"],
                    "message": log["message"]

                })

    return detected_events

def analyze_detection_severity(detected_events):

    severity_counts = {}

    for event in detected_events:

        severity = event["severity"]

        severity_counts[severity] = severity_counts.get(severity, 0) + 1

    return severity_counts

def generate_detection_report(severity_counts):

    print("\n===== DETECTION SEVERITY REPORT =====")

    if not severity_counts:

        print("No incidents detected.")
        return

    for severity, count in severity_counts.items():

        print(severity, ":", count, "incidents")

    total_incidents = sum(severity_counts.values())

    print("-----------------------------")

    print("Total incidents:", total_incidents)
    
def prioritize_incidents(detected_events):

    prioritized_events = sorted(

        detected_events,

        key=lambda event: SEVERITY_PRIORITY.get(
            event["severity"], 99
        )

    )

    return prioritized_events

def group_incidents(prioritized_events):

    grouped_incidents = {}

    for event in prioritized_events:

        rule_name = event["rule_name"]

        if rule_name not in grouped_incidents:

            grouped_incidents[rule_name] = {

                "rule_name": rule_name,
                "severity": event["severity"],
                "count": 0,
                "events": []

            }

        grouped_incidents[rule_name]["count"] += 1

        grouped_incidents[rule_name]["events"].append(event)

    return list(grouped_incidents.values())

def analyze_incident_frequency(grouped_incidents):

    for group in grouped_incidents:

        count = group["count"]

        if count >= 4:

            group["frequency_status"] = "FREQUENT"

        elif count >= 2:

            group["frequency_status"] = "REPEATED"

        else:

            group["frequency_status"] = "NORMAL"

    return grouped_incidents

def determine_escalation(grouped_incidents):

    for group in grouped_incidents:

        severity = group["severity"]

        frequency = group["frequency_status"]

        if severity == "CRITICAL":

            group["escalation_status"] = "IMMEDIATE"

        elif severity == "HIGH" and frequency == "FREQUENT":

            group["escalation_status"] = "ESCALATE"

        elif severity == "HIGH" and frequency == "REPEATED":

            group["escalation_status"] = "REVIEW"

        elif severity == "WARNING" and frequency == "FREQUENT":

            group["escalation_status"] = "REVIEW"

        else:

            group["escalation_status"] = "NORMAL"

    return grouped_incidents

def generate_escalation_report(grouped_incidents):

    print("\n===== INCIDENT ESCALATION REPORT =====")

    if not grouped_incidents:

        print("No incidents available for escalation.")
        return

    for group in grouped_incidents:

        print("\nRule:", group["rule_name"])

        print("Severity:", group["severity"])

        print("Frequency:", group["frequency_status"])

        print("Escalation:", group["escalation_status"])

        print("-----------------------------")

def generate_frequency_report(grouped_incidents):

    print("\n===== INCIDENT FREQUENCY REPORT =====")

    if not grouped_incidents:

        print("No incidents available for frequency analysis.")
        return

    for group in grouped_incidents:

        print("\nRule:", group["rule_name"])

        print("Severity:", group["severity"])

        print("Occurrences:", group["count"])

        print("Frequency:", group["frequency_status"])

        print("-----------------------------")
        
def generate_grouping_report(grouped_incidents):

    print("\n===== INCIDENT GROUPING REPORT =====")

    if not grouped_incidents:

        print("No incidents available for grouping.")
        return

    for group in grouped_incidents:

        print("\nRule:", group["rule_name"])

        print("Severity:", group["severity"])

        print("Occurrences:", group["count"])

        print("-----------------------------")
        

def generate_priority_report(prioritized_events):

    print("\n===== PRIORITIZED INCIDENT REPORT =====")

    if not prioritized_events:

        print("No incidents to prioritize.")
        return

    for index, event in enumerate(prioritized_events, start=1):

        print(
            index,
            "|",
            event["severity"],
            "|",
            event["rule_name"],
            "|",
            event["message"]
        )
        
        

if __name__ == "__main__":

    sample_logs = [

        {
            "date": "2026-11-27",
            "time": "10:00:00",
            "level": "ERROR",
            "message": "Unable to connect to database"
        },

        {
            "date": "2026-11-27",
            "time": "10:05:00",
            "level": "WARNING",
            "message": "Memory usage critical"
        },

        {
            "date": "2026-11-27",
            "time": "10:10:00",
            "level": "ERROR",
            "message": "Unauthorized login attempt detected"
        },

        {
            "date": "2026-11-27",
            "time": "10:15:00",
            "level": "INFO",
            "message": "Application started successfully"
        },

        {
            "date": "2026-11-27",
            "time": "10:20:00",
            "level": "ERROR",
            "message": "No space left on device"
        }

    ]

    detected_events = detect_rule_matches(sample_logs)

    print("===== DETECTED EVENTS =====")

    for event in detected_events:

        print(event)
        
    severity_counts = analyze_detection_severity(detected_events)
    generate_detection_report(severity_counts)
    
    prioritized_events = prioritize_incidents(detected_events)
    generate_priority_report(prioritized_events)

    #empty_counts = analyze_detection_severity([])
    #generate_detection_report(empty_counts)
    
    if __name__ == "__main__":
        grouped_incidents = group_incidents(prioritized_events)
        generate_grouping_report(grouped_incidents)
        
        grouped_incidents = analyze_incident_frequency(grouped_incidents)
        generate_frequency_report(grouped_incidents)
        
        grouped_incidents = determine_escalation(grouped_incidents)
        generate_escalation_report(grouped_incidents)
        
        incidents = create_incidents(grouped_incidents)
        generate_incident_report(incidents)
    
    