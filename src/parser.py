from datetime import datetime

VALID_LEVELS = {"INFO", "WARNING", "ERROR", "DEBUG", "CRITICAL"}


def parse_log(log_line):

    parts = log_line.strip().split()

    # Check whether the log has enough information
    if len(parts) < 3:
        return None

    # Handle ISO timestamp format
    if "T" in parts[0]:

        date, time = parts[0].split("T", 1)

        if len(parts) < 3:
            return None

        level_index = 1

    # Handle space-separated timestamp format
    else:

        if len(parts) < 4:
            return None

        date = parts[0]
        time = parts[1]

        level_index = 2

    # Validate date and time
    try:

        timestamp = date + " " + time

        datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")

    except ValueError:

        return None

    # Normalize severity
    level = parts[level_index].upper()

    if level not in VALID_LEVELS:
        level = "UNKNOWN"

    # Extract message
    message = " ".join(parts[level_index + 1:])

    if not message:
        return None

    # Create structured dictionary
    parsed_log = {
        "date": date,
        "time": time,
        "level": level,
        "message": message
    }

    return parsed_log