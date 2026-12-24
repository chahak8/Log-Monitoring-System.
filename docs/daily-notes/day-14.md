# Day 14 — Error Spike Detection

## 1. Objective

Build an error spike detector that identifies hours in which the number of errors reaches or exceeds a specified threshold.

Instead of counting errors again, this module reuses the hourly error analysis created on Day 13.

## 2. File Created

`src/spike_detector.py`

## 3. Concepts Learned

### A. Code Reusability

We imported an existing function from Day 13:

```python
from error_analyzer import analyze_errors_by_hour
```

This allows us to reuse existing functionality instead of writing duplicate code.

### B. Default Parameters

```python
def detect_error_spikes(hourly_counts, threshold=2):
```

- `hourly_counts`: Dictionary containing hourly error counts.
- `threshold`: Minimum number of errors required to classify an hour as a spike.
- `2` is the default threshold.

### C. Dictionary .items()

```python
for hour, count in hourly_counts.items():
```

`.items()` provides both dictionary keys and values.

Example:

```python
hourly_counts = {"09": 3, "10": 5}
```

The loop retrieves:

- First iteration: `hour = "09"`, `count = 3`
- Second iteration: `hour = "10"`, `count = 5`

### D. Threshold Comparison

```python
if count >= threshold:
```

Checks whether the error count reaches or exceeds the threshold.

Example:

- Count = 5, threshold = 3 → True
- Count = 2, threshold = 3 → False

### E. List Append and Dictionaries

```python
spikes.append({
    "hour": hour,
    "error_count": count
})
```

Stores detected spikes as dictionaries inside a list.

Example result:

```python
[
    {"hour": "09", "error_count": 4},
    {"hour": "12", "error_count": 6}
]
```

### F. Empty Lists

```python
if not spikes:
    return "No error spikes detected."
```

An empty list evaluates to False in a condition.

Therefore, `if not spikes` becomes True when no spikes have been detected.

### G. String Join

```python
return "\n".join(report)
```

Joins multiple strings using newline characters.

### H. Main Guard

```python
if __name__ == "__main__":
```

Ensures that the code inside this block runs when the file is executed directly.

## 4. Execution Flow

```text
collector.py
     |
     v
parsed_logs
     |
     v
error_analyzer.py
     |
     v
analyze_errors_by_hour()
     |
     v
hourly_counts
     |
     v
spike_detector.py
     |
     v
detect_error_spikes()
     |
     v
spikes
     |
     v
generate_spike_report()
     |
     v
Final Report
```

## 5. Testing

Command:

```bash
python3 src/spike_detector.py
```

Actual result:

```text
No error spikes detected.
```

Reason:

The sample logs contained only one ERROR during the 09:00 hour, while the default threshold was 2.

Therefore:

```python
1 >= 2
```

Evaluates to False.

The detector correctly reported no spikes.

## 6. Day 14 Outcome

Successfully implemented and tested:

- Reuse of the Day 13 analyzer.
- Hourly error spike detection.
- Configurable threshold.
- Storage of detected spikes.
- Generation of a readable spike report.
- Handling of cases where no spikes are detected.

**Status: Day 14 completed and integration test passed.**