

SEVERITY_LEVELS = {
    "DEBUG": "LOW",
    "INFO": "LOW",
    "WARNING": "MEDIUM",
    "ERROR": "HIGH",
    "CRITICAL": "CRITICAL"
}

def detect_errors(parsed_log):
    errors=[]
    
    for log in parsed_log:
        if log["level"] == "ERROR":
            errors.append(log)
            
    return errors

def detect_warnings(parsed_logs):
    warnings = []

    for log in parsed_logs:
        if log["level"] == "WARNING":
            warnings.append(log)

    return warnings

def generate_alerts(errors, warnings):

    processed = load_processed_incidents()

    new_alerts = 0

    all_incidents = errors + warnings

    with open("logs/alerts.log", "a") as alert_file, \
         open("logs/processed_alerts.log", "a") as processed_file:

        for log in all_incidents:

            incident_id = create_incident_id(log)

            if incident_id not in processed:

                severity = classify_severity(log)

                alert = f"[{severity}] {log['message']}\n"

                print(alert.strip())

                alert_file.write(alert)

                processed_file.write(incident_id + "\n")

                processed.add(incident_id)

                new_alerts += 1

    if new_alerts == 0:

        print("No new incidents detected.")

    else:

        print("New alerts generated:", new_alerts)
            
def create_incident_id(log):

    incident_id = f'{log["date"]}|{log["time"]}|{log["level"]}|{log["message"]}'

    return incident_id

def load_processed_incidents():

    processed = set()

    with open("logs/processed_alerts.log", "r") as file:

        for line in file:
            processed.add(line.strip())

    return processed

def classify_severity(log):

    level = log["level"]

    severity = SEVERITY_LEVELS.get(level, "UNKNOWN")

    return severity
            
from collector import parsed_logs

errors = detect_errors(parsed_logs)

print("Detected Errors:")
print(errors)

warnings = detect_warnings(parsed_logs)

print("Detected Warnings:")
print(warnings)

def generate_log_summary(parsed_logs):

    counts = {}

    for log in parsed_logs:

        level = log["level"]

        counts[level] = counts.get(level, 0) + 1
        
        
        total_logs = len(parsed_logs)

    error_count = counts.get("ERROR", 0)

    if total_logs > 0:

        error_percentage = (error_count / total_logs) * 100

    else:

        error_percentage = 0

    print("Error Percentage:", round(error_percentage, 2), "%")
        

    print("\n===== LOG ANALYTICS REPORT =====")

    for level, count in counts.items():

        print(level, ":", count)

    print("Total Logs:", len(parsed_logs))

    return counts

print("\n===== SYSTEM REPORT =====")
print("Total logs:", len(parsed_logs))
print("Total errors:", len(errors))
print("Total warnings:", len(warnings))

generate_alerts(errors, warnings)
