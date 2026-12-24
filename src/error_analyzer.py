
def analyze_errors_by_hour(parsed_logs):

    error_counts = {}

    for log in parsed_logs:

        if log["level"] == "ERROR":

            hour = log["time"][:2]

            error_counts[hour] = error_counts.get(hour, 0) + 1

    return error_counts


def generate_error_report(parsed_logs):

    error_counts = analyze_errors_by_hour(parsed_logs)

    print("\n===== HOURLY ERROR REPORT =====")

    if not error_counts:
        print("No errors detected.")
        return error_counts

    for hour, count in sorted(error_counts.items()):

        print(hour + ":00 =", count, "errors")

    return error_counts


def find_peak_error_hour(error_counts):

    if not error_counts:
        print("No errors available for analysis.")
        return None

    peak_hour = max(error_counts, key=error_counts.get)

    print("\n===== PEAK ERROR ANALYSIS =====")
    print("Most problematic hour:", peak_hour + ":00")
    print("Total errors:", error_counts[peak_hour])

    return peak_hour