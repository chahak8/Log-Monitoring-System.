import sys

sys.path.append("src")

from rule_engine import analyze_incident_frequency


test_incidents = [

    {
        "rule_name": "Database Failure Detection",
        "severity": "HIGH",
        "count": 1
    },

    {
        "rule_name": "Unauthorized Access Detection",
        "severity": "CRITICAL",
        "count": 2
    },

    {
        "rule_name": "Memory Usage Detection",
        "severity": "WARNING",
        "count": 5
    }

]


result = analyze_incident_frequency(test_incidents)

for incident in result:

    print(
        incident["rule_name"],
        "|",
        incident["count"],
        "|",
        incident["frequency_status"]
    )