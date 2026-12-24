from datetime import datetime

def filter_logs_by_date(parsed_logs, target_date):
    filtered_logs=[]
    
    for log in parsed_logs:
        if log["date"]==target_date:
            filtered_logs.append(log)
    
    return filtered_logs

def generate_daily_report(parsed_logs, target_date):

    daily_logs = filter_logs_by_date(parsed_logs, target_date)

    errors = 0
    warnings = 0
    info = 0

    for log in daily_logs:

        if log["level"] == "ERROR":
            errors += 1

        elif log["level"] == "WARNING":
            warnings += 1

        elif log["level"] == "INFO":
            info += 1

    print("\n===== DAILY INCIDENT REPORT =====")

    print("Date:", target_date)

    print("Total Logs:", len(daily_logs))

    print("Errors:", errors)

    print("Warnings:", warnings)

    print("Info:", info)

    return daily_logs

def filter_logs_by_time(parsed_logs, start_time, end_time):

    filtered_logs = []

    for log in parsed_logs:

        log_time = datetime.strptime(log["time"], "%H:%M:%S").time()

        start = datetime.strptime(start_time, "%H:%M:%S").time()

        end = datetime.strptime(end_time, "%H:%M:%S").time()

        if start <= log_time <= end:

            filtered_logs.append(log)

    return filtered_logs

from collector import parsed_logs

target_date = "2026-11-24"

generate_daily_report(parsed_logs, target_date)

morning_logs = filter_logs_by_time(
    parsed_logs,
    "09:00:00",
    "12:00:00"
)

print("\n===== MORNING LOG REPORT =====")
print("Total morning logs:", len(morning_logs))