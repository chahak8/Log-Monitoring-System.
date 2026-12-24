# DAY 03 — Log Collection Architecture

## 1. What is a Log Collector?

A Log Collector gathers logs from a system and makes them available for further processing.

## 2. Reading log files with Python

Python can read files using:

```python
file = open("auth.log", "r")
content = file.read()
file.close()
```

We will later use safer file-handling techniques.

## 3. Batch vs Real-time collection

**Batch collection:**
- Collects logs periodically.
- Processes them at intervals.
- Detection may be delayed.

**Real-time collection:**
- Processes new events continuously.
- Helps identify suspicious activity sooner.

SENTINEL will initially use file-based collection and later move towards continuous monitoring.

## 4. Centralized log collection

Logs from multiple servers can be collected in one central system.

Advantages:
- One monitoring location.
- Easier maintenance.
- Easier correlation of events across servers.

## 5. Duplicate log processing

If the same log entry is processed multiple times, detection counts can become inaccurate.

For example, one failed login might accidentally be counted twice.

We will eventually handle this using techniques such as tracking file offsets and event identifiers.

## 6. SENTINEL architecture

Linux log source
→ Collector
→ Parser
→ Normalizer
→ Detection Engine
→ Incident Manager
→ Database
→ Alert System
→ Dashboard

## 7. Important takeaway

The Collector gathers information; it does not decide whether an event is suspicious.

## 8. Revision questions

1. What does a Log Collector do?
2. What is batch collection?
3. What is real-time collection?
4. Why is centralized logging useful?
5. Why can duplicate processing be dangerous?