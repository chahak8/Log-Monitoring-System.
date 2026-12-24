DAY 12 — HOURLY LOG ANALYTICS
1. What is hourly log analysis?
Hourly log analysis means grouping system logs according to the hour in which they occurred.

It helps identify:
- Hours with the highest number of logs.
- Periods of increased system activity.
- Possible patterns in system behaviour.
Example:
Hour	Total logs
09:00	3
10:00	5
11:00	2

2. String slicing
String slicing extracts a portion of a string.

Syntax:
string[start:end]


Example:
time = "09:35:20"hour = time[:2]


Output:
09

[:2] extracts characters from index 0 up to, but not including, index 2.
3. Dictionaries
Dictionaries store information as key-value pairs.

Example:
hourly_counts = {    "09": 3,    "10": 5,    "11": 2}


Here:
- Keys represent hours.
- Values represent the number of logs.
4. Dictionary .get() method
Syntax:
dictionary.get(key, default_value)


Example:
hourly_counts.get("09", 0)


If "09" exists, it returns its value.

If "09" doesn't exist, it returns 0.
5. Counting logs
hourly_counts[hour] = hourly_counts.get(hour, 0) + 1


This statement:
1. Checks whether the hour exists.
2. Retrieves its existing count or 0.
3. Adds 1.
4. Stores the updated count.
6. Sorting dictionary items
sorted(hourly_counts.items())


Returns sorted key-value pairs.

Useful for displaying hourly reports in chronological order.
7. Finding the maximum value
max(hourly_counts, key=hourly_counts.get)


Returns the key associated with the highest dictionary value.
8. Handling empty dictionaries
if not hourly_counts:


Checks whether the dictionary is empty.

9. Project file
src/hourly_analyzer.py

Contains three functions:
Function	Purpose
analyze_logs_by_hour()	Counts logs per hour
generate_hourly_report()	Displays hourly statistics
find_busiest_hour()	Finds the hour with the highest number of logs


imp:

max(dictionary, key=dictionary.get) finds the dictionary key whose value is highest.
