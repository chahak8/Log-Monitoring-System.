DAY 6 — Log Detection & Alert Generation
1. What did we build?
Until Day 5, we had developed the basic log collection and parsing pipeline.

On Day 6, we worked on making our system intelligent enough to identify errors and warnings from logs and generate alerts.
2. Understanding the concept
A monitoring system needs to identify different types of events.
Log Level	Meaning	Example
INFO	Normal operation	User login successful
WARNING	Something needs attention	High memory usage
ERROR	Something went wrong	Database connection failed
CRITICAL	Serious failure	Complete system failure


Important distinction:
- Logs record what happened.
- Detection identifies important events.
- Alerts notify us about those events.
3. Our detector.py
We created a file:
src/
    detector.py

Its responsibility was to:
1. Read the parsed log information.
2. Identify ERROR-level events.
3. Identify WARNING-level events.
4. Generate appropriate alerts.
5. Store the alerts in logs/alerts.log.
4. Understanding the output
Our system generated:
CRITICAL ALERT: Database connection failed
WARNING ALERT: High memory usage detected

This means our detector successfully identified important events.
5. Important concepts to remember
Concept	Meaning
Log Detection	Identifying important events in logs
Alert Generation	Creating notifications for detected events
ERROR	Indicates a failure
WARNING	Indicates a potential problem
Detector	Component responsible for identifying events


Day 6 revision questions
1. What is the responsibility of a log detector?
2. What is the difference between ERROR and WARNING?
3. Why do monitoring systems generate alerts?
4. What is the purpose of alerts.log?