import sys

sys.path.append("src")

from rule_engine import determine_escalation


test_incidents = [

    {
        "rule_name": "Unauthorized Access Detection",
        "severity": "CRITICAL",
        "frequency_status": "NORMAL"
    },

    {
        "rule_name": "Database Failure Detection",
        "severity": "HIGH",
        "frequency_status": "FREQUENT"
    },

    {
        "rule_name": "Disk Space Detection",
        "severity": "HIGH",
        "frequency_status": "REPEATED"
    },

    {
        "rule_name": "Memory Usage Detection",
        "severity": "WARNING",
        "frequency_status": "FREQUENT"
    },

    {
        "rule_name": "CPU Usage Detection",
        "severity": "WARNING",
        "frequency_status": "NORMAL"
    }

]


result = determine_escalation(test_incidents)


for incident in result:

    print(
        incident["rule_name"],
        "|",
        incident["severity"],
        "|",
        incident["frequency_status"],
        "|",
        incident["escalation_status"]
    )