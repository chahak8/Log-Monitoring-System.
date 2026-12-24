DAY 11 REVISION NOTES
Save these as docs/day-11-notes.md.
Important Concepts
1. Timestamp: Represents the date and time when an event occurred.

2. datetime module: Python's built-in module for handling dates and times.

3. datetime.now(): Returns the current local date and time.

4. strptime(): Converts a date/time string into a datetime object.

5. Date Filtering: Selects logs belonging to a particular date.

6. Time Filtering: Selects logs within a specified time interval.

7. Daily Incident Report: Summarises incidents recorded on a particular date.
Important Python Syntax
from datetime import datetime


datetime.now()


datetime.strptime("2026-11-24", "%Y-%m-%d")


filtered_logs.append(log)


if log["date"] == target_date:


Day 11 Interview Questions
1. What is a timestamp?
2. Why do monitoring systems need timestamps?
3. What is the datetime module?
4. What is the difference between strptime() and now()?
5. What is date-based filtering?
6. Why do we need time-based log analysis?