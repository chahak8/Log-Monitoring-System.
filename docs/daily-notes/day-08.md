DAY 8 NOTES
Duplicate Alert Prevention (Deduplication)
1. Problem Statement
Our monitoring system previously generated the same alerts every time we executed detector.py.

For example:

First execution:
CRITICAL ALERT: Database connection failed
WARNING ALERT: High memory usage detected

Second execution:
CRITICAL ALERT: Database connection failed
WARNING ALERT: High memory usage detected

This created unnecessary duplicate alerts.

We needed a mechanism to identify incidents that had already been processed.
2. What is Deduplication?
Deduplication is the process of identifying and preventing duplicate records or events from being processed multiple times.

Example:
Incident	Action
Database failure (first occurrence)	Generate alert
Same database failure again	Skip alert
New memory warning	Generate alert
Same memory warning again	Skip alert


3. Why did we use Python Sets?
A set is a collection that stores unique elements.

Example:
incidents = set()incidents.add("Database failed")incidents.add("High memory")incidents.add("Database failed")print(len(incidents))


Output:
2

The duplicate value is automatically ignored.

Important limitation: Sets exist in memory. When Python terminates, their contents disappear.

That's why we needed persistent storage.
4. Persistent Storage
We created a new file:
logs/
    alerts.log
    processed_alerts.log

File	Purpose
alerts.log	Stores generated alerts
processed_alerts.log	Stores previously processed incident IDs


This allows our system to remember incidents even after restarting Python.
5. Incident ID
An incident ID uniquely identifies an incident using its attributes.

We used:
- Date
- Time
- Log level
- Message
Implementation:
def create_incident_id(log):    incident_id = f'{log["date"]}|{log["time"]}|{log["level"]}|{log["message"]}'    return incident_id


Example:
2026-11-24|09:06:10|ERROR|Database connection failed

6. Loading Previously Processed Incidents
def load_processed_incidents():    processed = set()    with open("logs/processed_alerts.log", "r") as file:        for line in file:            processed.add(line.strip())    return processed


Important concepts:
Function	Purpose
set()	Creates an empty set
.add()	Adds an element
.strip()	Removes surrounding whitespace
len()	Returns the number of elements
not in	Checks whether an element is absent


7. Deduplication Logic
The basic logic:
if incident_id not in processed:    # Generate alert    processed.add(incident_id)


If the incident already exists, the system skips it.

If it doesn't exist, the system generates an alert and records the incident ID.

8. Day 8 Architecture
Our monitoring pipeline now looks like:
       Log Files
           |
           v
     Log Collector
           |
           v
       Log Parser
           |
           v
      Log Detector
           |
           v
   Generate Incident ID
           |
           v
 Check Processed Incidents
           |
       /       \
      /         \
   Exists     New Incident
      |            |
      v            v
    Skip       Generate Alert
                   |
                   v
             Save Incident ID

9. What did we learn?
- Deduplication
- Python sets
- Persistent storage
- Incident identification
- f-strings
- File reading and writing
- .strip()
- Membership operators

Day 8 Revision Questions
1. What is deduplication?
2. Why can't we use only a Python set for permanent incident storage?
3. What is the purpose of processed_alerts.log?
4. What does .strip() do?
5. What is an incident ID?
6. What does if incident_id not in processed check?