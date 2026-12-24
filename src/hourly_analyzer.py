 
def analyze_logs_by_hour(parsed_logs):

    hourly_counts = {}

    for log in parsed_logs:

        hour = log["time"][:2]

        hourly_counts[hour] = hourly_counts.get(hour, 0) + 1

    return hourly_counts

def generate_hourly_report(parsed_log):
    
    hourly_counts=analyze_logs_by_hour(parsed_logs)
    
    print("\n===== HOURLY LOG ANALYTICS =====")
    
    for hour, count in sorted(hourly_counts.items()):
        
         print(hour + ":00 =", count, "logs")
        
    return hourly_counts

def find_busiest_hour(hourly_counts):
    
    if not hourly_counts:
        print("no logs available")
        return None
    
    busiest_hour = max(hourly_counts, key=hourly_counts.get)
    print("\nBusiest Hour:", busiest_hour + ":00")
    print("Total Logs:", hourly_counts[busiest_hour])

    return busiest_hour
    
    

from collector import parsed_logs

hourly_data = generate_hourly_report(parsed_logs)

find_busiest_hour(hourly_data)
    
    
    
    