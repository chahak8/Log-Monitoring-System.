from error_analyzer import analyze_errors_by_hour
from collector import parsed_logs


#hourly_counts = analyze_errors_by_hour(parsed_logs)

def detect_error_spikes(error_counts, threshold=2):
    
    spikes=[]
    
    for hour, count in error_counts.items():
        if count>=threshold:
            spikes.append({"hour":hour, "error_count":count})
            
    return spikes

def generate_spike_report(spikes):

    if not spikes:
        return "No error spikes detected."

    report = []

    report.append("===== ERROR SPIKE REPORT =====")

    for spike in spikes:

        report.append(
            f"{spike['hour']}:00 - {spike['error_count']} errors"
        )

    return "\n".join(report)

if __name__ == "__main__":

    hourly_counts = analyze_errors_by_hour(parsed_logs)

    spikes = detect_error_spikes(hourly_counts)

    report = generate_spike_report(spikes)

    print(report)
    
