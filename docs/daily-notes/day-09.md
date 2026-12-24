DAY 9 NOTES
Alert Severity & Incident Classification

1. What is Severity Classification?
Severity classification is the process of categorising incidents according to their importance and potential impact on a system.

It helps developers prioritise incidents and respond to serious failures first.
2. Five Log Levels
Log Level	Severity	Purpose
DEBUG	LOW	Detailed debugging information
INFO	LOW	Normal application activity
WARNING	MEDIUM	Potential problems
ERROR	HIGH	Failed operations
CRITICAL	CRITICAL	Severe system failures


3. Python Dictionary
We used a dictionary to map log levels to severity levels.
SEVERITY_LEVELS = {    "DEBUG": "LOW",    "INFO": "LOW",    "WARNING": "MEDIUM",    "ERROR": "HIGH",    "CRITICAL": "CRITICAL"}


A dictionary stores information in key-value pairs.

Example:
SEVERITY_LEVELS["ERROR"]


Output:
HIGH

4. Classification Function
def classify_severity(log):    level = log["level"]    severity = SEVERITY_LEVELS.get(level, "UNKNOWN")    return severity


This function extracts the log level and returns its corresponding severity.
5. Important Python Concepts
Concept	Meaning
Dictionary	Stores key-value pairs
.get()	Retrieves a value using a key
return	Sends a result back from a function
Variable	Stores information
Classification	Groups incidents into categories


6. Alert Generation
Previously, we used hardcoded alert messages.

Now we dynamically generate alerts:
alert = f"[{severity}] {log['message']}\n"


Example output:
[MEDIUM] High memory usage detected
[HIGH] Database connection failed

7. Why is Severity Classification Important?

1. Helps prioritise incidents.
2. Makes troubleshooting easier.
3. Helps identify serious failures.
4. Reduces unnecessary notifications.
5. Improves incident response.


8. Day 9 Revision Questions

1. What is severity classification?
2. Differentiate between WARNING, ERROR and CRITICAL.
3. What is a Python dictionary?
4. What does .get() do?
5. Why do monitoring systems need severity levels?
6. What is the purpose of classify_severity()?