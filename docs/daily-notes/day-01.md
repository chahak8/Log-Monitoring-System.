# Day 1 – Introduction to Logs

## 1. Today's Learning Goals
- Understand what logs are.
- Understand what log files are.
- Learn why logs are important in real-world systems.

## 1. What are logs?

Logs are records of events occurring in a computer system, server, or application.

Examples:
- Successful login
- Failed login
- Application crash
- System startup
- Network connection

## 2. What is a log file?

A log file stores multiple log entries, usually in chronological order.

## 3. Why is log monitoring important?

Manually checking thousands of log entries is:
- Time-consuming
- Prone to human error
- Inefficient for large systems
- Too slow for immediate detection

Automated log monitoring helps identify suspicious patterns.

## 4. Components of SENTINEL

1. Log Collector — collects logs.
2. Log Parser — extracts information from logs.
3. Detection Engine — identifies suspicious patterns.
4. Incident Manager — records potential security incidents.
5. Alert System — notifies administrators.

## 5. Important terminology

**Brute-force attack:** An attempt to guess login credentials through repeated attempts.

**False positive:** A legitimate activity incorrectly identified as suspicious.

**Detection rule:** A condition used to identify a potentially suspicious event.

## 6. Example detection rule

If an IP address produces 5 or more failed login attempts within 2 minutes, SENTINEL generates a potential security alert.

## 7. Important takeaway

A failed login does not automatically mean a system has been hacked. Multiple suspicious events and their context must be investigated.

## 8. Revision questions

1. What are logs?
2. Why is manual log monitoring inefficient?
3. What is a brute-force attack?
4. What is a false positive?
5. What are the main components of SENTINEL?