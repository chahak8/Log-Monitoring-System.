DAY 10 NOTES
Log Analytics & Statistical Reporting
Save these notes as:

docs/day-10-notes.md
1. What is Log Analytics?
Log analytics is the process of examining log data to identify patterns, calculate statistics and understand system behaviour.

It helps developers understand how their applications are performing.
2. Why do we need Log Analytics?
Monitoring systems can generate thousands of logs every day.

Manually examining every log is inefficient.

Log analytics helps to:
- Count errors and warnings.
- Identify frequently occurring failures.
- Calculate error percentages.
- Generate statistical reports.
- Understand application behaviour.
3. Counting Log Levels Using Dictionaries
We use Python dictionaries to store the number of occurrences of each log level.

Example:
logs = ["INFO", "ERROR", "INFO", "WARNING", "ERROR"]counts = {}for level in logs:    counts[level] = counts.get(level, 0) + 1print(counts)


Output:
{'INFO': 2, 'ERROR': 2, 'WARNING': 1}

4. Understanding Important Python Concepts
Concept	Meaning
{}	Creates an empty dictionary
.get()	Retrieves a dictionary value
.items()	Returns key-value pairs
len()	Returns the number of elements
round()	Rounds a numerical value
for loop	Iterates through elements


5. Log Summary Function
def generate_log_summary(parsed_logs):    counts = {}    for log in parsed_logs:        level = log["level"]        counts[level] = counts.get(level, 0) + 1    print("\n===== LOG ANALYTICS REPORT =====")    for level, count in counts.items():        print(level, ":", count)    print("Total Logs:", len(parsed_logs))    return counts


6. Error Percentage
Error percentage tells us what proportion of total logs represent errors.

Formula:
\[
Error\ Percentage =
\frac{Total\ Errors}{Total\ Logs}\times100
\]
Example:

Total logs = 200

Errors = 40

Error percentage = 20%.

Python implementation:
total_logs = len(parsed_logs)error_count = counts.get("ERROR", 0)if total_logs > 0:    error_percentage = (error_count / total_logs) * 100else:    error_percentage = 0print("Error Percentage:", round(error_percentage, 2), "%")


7. Day 10 Architecture
       LOG FILES
           |
           v
      LOG COLLECTOR
           |
           v
        LOG PARSER
           |
           v
       LOG DETECTOR
           |
           v
      LOG ANALYTICS
           |
           v
    COUNT LOG LEVELS
           |
           v
    CALCULATE ERROR %
           |
           v
     SUMMARY REPORT

8. Day 10 Interview Questions

1. What is log analytics?
2. Why are dictionaries useful for counting log occurrences?
3. What is the difference between .get() and .items()?
4. How do you calculate error percentage?
5. Why is statistical reporting important in monitoring systems?