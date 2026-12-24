# DAY 13 — ERROR TREND ANALYSIS

## 1. What is Error Trend Analysis?

Error trend analysis means analysing system errors to identify patterns and understand when failures occur.

It helps:
- Identify hours with the highest number of errors.
- Detect periods of increased system failures.
- Investigate recurring system problems.
- Understand application behaviour.

Example:

| Hour | Errors |
|---|---:|
| 09:00 | 2 |
| 10:00 | 7 |
| 11:00 | 3 |

Here, 10:00 is the peak error hour.

## 2. Filtering ERROR Logs

We use a condition to identify logs whose level is ERROR.

```python
if log["level"] == "ERROR":
```

This checks whether the current log's level is equal to ERROR.

Only matching logs are processed.

Example:

```python
{"time": "09:15:32", "level": "ERROR"}
```

The condition is True.

But:

```python
{"time": "09:20:32", "level": "INFO"}
```

The condition is False.

## 3. Extracting the Hour

```python
hour = log["time"][:2]
```

This extracts the first two characters of the time string.

Example:

```python
time = "09:15:32"
hour = time[:2]
```

Output:

```text
09
```

This is called string slicing.

## 4. Counting Errors Using Dictionaries

```python
error_counts = {}

for log in parsed_logs:

    if log["level"] == "ERROR":

        hour = log["time"][:2]

        error_counts[hour] = error_counts.get(hour, 0) + 1
```

Explanation:

- `error_counts = {}` creates an empty dictionary.
- `for log in parsed_logs` examines every log.
- `if log["level"] == "ERROR"` filters error logs.
- `log["time"][:2]` extracts the hour.
- `.get(hour, 0)` retrieves the existing count or returns 0.
- `+ 1` increases the count.

Example result:

```python
{
    "09": 2,
    "10": 1,
    "11": 3
}
```

## 5. Generating an Error Report

```python
def generate_error_report(parsed_logs):

    error_counts = analyze_errors_by_hour(parsed_logs)

    print("\n===== HOURLY ERROR REPORT =====")

    if not error_counts:
        print("No errors detected.")
        return error_counts

    for hour, count in sorted(error_counts.items()):

        print(hour + ":00 =", count, "errors")

    return error_counts
```

This function:
1. Calls the error analysis function.
2. Checks whether errors exist.
3. Sorts the results.
4. Displays the hourly error count.
5. Returns the dictionary.

## 6. Finding the Peak Error Hour

```python
peak_hour = max(error_counts, key=error_counts.get)
```

The `max()` function finds the key associated with the highest dictionary value.

Example:

```python
error_counts = {
    "09": 4,
    "10": 7,
    "11": 2
}
```

Python compares the values 4, 7 and 2.

The highest value is 7.

Its corresponding key is "10".

Therefore:

```python
peak_hour = "10"
```

### Understanding key=

The `key` parameter tells max() which function to use when comparing items.

`error_counts.get` is passed as a function reference.

Python automatically supplies each dictionary key to it.

It retrieves the associated value for comparison.

Important difference:

```python
error_counts.get("09")
```

Calls the method immediately.

```python
error_counts.get
```

Passes the method itself to another function.

## 7. Returning Values

```python
return error_counts
```

Returns the calculated dictionary so other functions can use it.

Printing displays information, while returning makes the value available to other parts of the program.

## 8. Complete Project File

File: `src/error_analyzer.py`

The file contains:

- `analyze_errors_by_hour()` — counts errors for every hour.
- `generate_error_report()` — displays hourly error statistics.
- `find_peak_error_hour()` — identifies the hour with the highest number of errors.

## 9. Running the Program

```bash
python3 src/error_analyzer.py
```

## 10. Day 13 Concepts Learned

|1 Concept   |              Purpose                      
|2Dictionary | Stores hour-wise error counts             
|3Conditional|
  statement    Filters ERROR logs                        
|4String     |
  slicing    Extracts the hour                         
|5`.get()`   | Retrieves dictionary values               
|6`.items()` | Retrieves key-value pairs 
|7`sorted()` | Sorts report data 
|8 max()`    | Finds the highest value 
|9`key=`     | Specifies how max compares items 
|10`return`   | Sends calculated results to another function 